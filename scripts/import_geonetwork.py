#!/usr/bin/env python3
"""Import ISO 19115/19139 XML metadata records into GeoNetwork."""

from __future__ import annotations

import argparse
import copy
import sys
import uuid
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

import requests


GEONETWORK_URL = "http://localhost:8081/geonetwork"
USERNAME = "admin"
PASSWORD = "admin"
XML_DIR = Path("xml")
DEFAULT_GROUP_NAME = "sample"

NS = {
    "gmd": "http://www.isotc211.org/2005/gmd",
    "gco": "http://www.isotc211.org/2005/gco",
}


class ImportErrorWithResponse(Exception):
    def __init__(self, message: str, response: requests.Response | None = None):
        super().__init__(message)
        self.response = response


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Import ISO 19115/19139 XML records from xml/ into GeoNetwork."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("xml_file", nargs="?", help="Path to one XML file to import.")
    mode.add_argument("--all", action="store_true", help="Import all XML files in xml/.")
    return parser.parse_args()


def xsrf_token(session: requests.Session) -> str | None:
    return session.cookies.get("XSRF-TOKEN")


def xsrf_headers(session: requests.Session) -> dict[str, str]:
    token = xsrf_token(session)
    return {"X-XSRF-TOKEN": token} if token else {}


def request_json(response: requests.Response) -> Any:
    try:
        return response.json()
    except ValueError:
        return None


def response_excerpt(response: requests.Response, limit: int = 500) -> str:
    text = response.text.strip().replace("\n", " ")
    return text[:limit]


def connect() -> requests.Session:
    session = requests.Session()
    session.headers.update({"Accept": "application/json"})

    # Prime the session and obtain the XSRF cookie used by GeoNetwork 4.x.
    response = session.get(f"{GEONETWORK_URL}/srv/api/doc", timeout=30)
    if response.status_code >= 400:
        raise ImportErrorWithResponse(
            f"No se pudo consultar OpenAPI de GeoNetwork: HTTP {response.status_code}",
            response,
        )

    login = session.post(
        f"{GEONETWORK_URL}/signin",
        data={"username": USERNAME, "password": PASSWORD},
        headers=xsrf_headers(session),
        allow_redirects=False,
        timeout=30,
    )
    if login.status_code not in (200, 204, 302):
        raise ImportErrorWithResponse(
            f"No se pudo autenticar en GeoNetwork: HTTP {login.status_code}", login
        )

    me = session.get(
        f"{GEONETWORK_URL}/srv/api/me",
        headers=xsrf_headers(session),
        timeout=30,
    )
    if me.status_code != 200:
        raise ImportErrorWithResponse(
            f"Autenticación no confirmada: HTTP {me.status_code}", me
        )
    return session


def default_group(session: requests.Session) -> str:
    response = session.get(
        f"{GEONETWORK_URL}/srv/api/groups",
        headers=xsrf_headers(session),
        timeout=30,
    )
    if response.status_code != 200:
        raise ImportErrorWithResponse(
            f"No se pudieron consultar grupos: HTTP {response.status_code}", response
        )

    groups = request_json(response) or []
    if not groups:
        raise ImportErrorWithResponse("GeoNetwork no devolvió grupos disponibles.", response)

    for group in groups:
        if group.get("name") == DEFAULT_GROUP_NAME:
            return str(group["id"])

    return str(groups[0]["id"])


def xml_files(args: argparse.Namespace) -> list[Path]:
    if args.all:
        files = sorted(XML_DIR.glob("*.xml"))
        if not files:
            raise SystemExit("No se encontraron XML en xml/.")
        return files

    path = Path(args.xml_file)
    if not path.exists():
        raise SystemExit(f"No existe el archivo: {path}")
    if path.suffix.lower() != ".xml":
        raise SystemExit(f"El archivo no parece XML: {path}")
    return [path]


def load_xml_with_new_uuid(path: Path) -> tuple[bytes, str]:
    try:
        tree = ET.parse(path)
    except ET.ParseError as exc:
        raise ImportErrorWithResponse(f"XML mal formado: {exc}") from exc

    root = copy.deepcopy(tree.getroot())
    identifier = root.find("./gmd:fileIdentifier/gco:CharacterString", NS)
    if identifier is None:
        raise ImportErrorWithResponse("No se encontró gmd:fileIdentifier/gco:CharacterString.")

    new_uuid = str(uuid.uuid4())
    identifier.text = new_uuid
    return ET.tostring(root, encoding="utf-8", xml_declaration=False), new_uuid


def extract_imported_uuid(payload: Any, fallback_uuid: str) -> str:
    if isinstance(payload, dict):
        metadata_infos = payload.get("metadataInfos")
        if isinstance(metadata_infos, dict):
            for reports in metadata_infos.values():
                if isinstance(reports, list):
                    for report in reports:
                        found = extract_imported_uuid(report, "")
                        if found:
                            return found

        for key in ("metadata", "records", "infos", "successes"):
            value = payload.get(key)
            if isinstance(value, list):
                for item in value:
                    found = extract_imported_uuid(item, "")
                    if found:
                        return found
            if isinstance(value, dict):
                found = extract_imported_uuid(value, "")
                if found:
                    return found

        for key in ("uuid", "metadataUuid", "metadataUUID"):
            value = payload.get(key)
            if isinstance(value, str) and value:
                return value
    if isinstance(payload, list):
        for item in payload:
            found = extract_imported_uuid(item, "")
            if found:
                return found
    return fallback_uuid


def import_record(
    session: requests.Session, path: Path, group_id: str
) -> tuple[int, str, str | None]:
    xml_content, generated_uuid = load_xml_with_new_uuid(path)

    params = {
        "metadataType": "METADATA",
        "uuidProcessing": "NOTHING",
        "group": group_id,
        "rejectIfInvalid": "false",
        "publishToAll": "true",
        "transformWith": "_none_",
    }
    files = {
        "file": (
            path.name,
            xml_content,
            "application/xml",
        )
    }

    response = session.post(
        f"{GEONETWORK_URL}/srv/api/records",
        params=params,
        files=files,
        headers=xsrf_headers(session),
        timeout=120,
    )

    payload = request_json(response)
    imported_uuid = extract_imported_uuid(payload, generated_uuid)

    if response.status_code not in (200, 201):
        error = response_excerpt(response)
        return response.status_code, imported_uuid, error or "Sin detalle de error."

    # publishToAll should publish XML imports, but call publish explicitly as a guard.
    publish = session.put(
        f"{GEONETWORK_URL}/srv/api/records/{imported_uuid}/publish",
        headers=xsrf_headers(session),
        timeout=30,
    )
    if publish.status_code not in (200, 201, 204):
        return (
            response.status_code,
            imported_uuid,
            f"Importado, pero publicación falló: HTTP {publish.status_code} {response_excerpt(publish)}",
        )

    return response.status_code, imported_uuid, None


def main() -> int:
    args = parse_args()
    files = xml_files(args)

    try:
        session = connect()
        group_id = default_group(session)
    except ImportErrorWithResponse as exc:
        print(f"ERROR inicial: {exc}", file=sys.stderr)
        if exc.response is not None:
            print(response_excerpt(exc.response), file=sys.stderr)
        return 1

    exit_code = 0
    for path in files:
        try:
            status, imported_uuid, error = import_record(session, path, group_id)
        except ImportErrorWithResponse as exc:
            print(f"{path}\tERROR\t{exc}")
            exit_code = 1
            continue
        except requests.RequestException as exc:
            print(f"{path}\tERROR\t{exc}")
            exit_code = 1
            continue

        if error:
            print(f"{path}\tHTTP {status}\tUUID {imported_uuid}\tERROR {error}")
            exit_code = 1
        else:
            print(f"{path}\tHTTP {status}\tUUID {imported_uuid}\tOK")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
