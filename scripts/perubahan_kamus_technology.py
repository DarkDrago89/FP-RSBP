"""Perubahan kamus Technology hasil tinjauan Agil, 7 Des 2026 (dev saja, tanpa split test).

Dijalankan sekali; idempoten (alias/entri yang sudah ada tidak digandakan).
    .venv\\Scripts\\python.exe scripts\\perubahan_kamus_technology.py
Sumber bukti: reports/review/kandidat_tag_tak_terpetakan.csv dan konteks_alias_ambigu.csv.
"""

import csv
from pathlib import Path

PATH = Path("resource/dictionaries/technology.csv")

# Teknologi baru: nama -> (kategori, alias). Semua muncul sebagai tag/kalimat di korpus non-test.
NEW = {
    "Struts": ("Backend Framework", "struts;apache struts"),
    "MyBatis": ("Backend Framework", "mybatis;mybaitis;ibatis"),
    "Quarkus": ("Backend Framework", "quarkus"),
    "Micronaut": ("Backend Framework", "micronaut"),
    "Entity Framework": ("Backend Framework", "entity framework;entity framework core;ef core"),
    "CakePHP": ("Backend Framework", "cakephp;cake php"),
    "Oracle Forms": ("Backend Framework", "oracle forms;oracle form;oracle reports;oracle form/report"),
    "Elixir": ("Programming Language", "elixir"),
    "Groovy": ("Programming Language", "groovy"),
    "VBScript": ("Programming Language", "vbscript"),
    "SAPUI5": ("Frontend Framework", "sapui5;openui5"),
    "Sencha Ext JS": ("Frontend Framework", "sencha;ext js;extjs"),
    "RequireJS": ("Frontend Framework", "require.js;requirejs"),
    "D3.js": ("Frontend Framework", "d3.js;d3js"),
    "Cordova": ("Mobile Framework", "cordova;apache cordova;phonegap"),
    "OData": ("API & Integration", "odata"),
    "AJAX": ("API & Integration", "ajax"),
    "Apache Camel": ("API & Integration", "apache camel"),
    "Zapier": ("API & Integration", "zapier"),
    "Adobe Experience Manager": ("CMS", "adobe experience manager;aem"),
    "Webflow": ("CMS", "webflow"),
    "WebLogic": ("Web Server", "weblogic;oracle weblogic"),
    "Veeam": ("Networking & System Administration", "veeam;veeam backup"),
    "Mercurial": ("Version Control", "mercurial"),
    "Maven": ("CI/CD Tool", "maven;gradle"),
    "Mockito": ("Testing Tool", "mockito"),
    "Mocha": ("Testing Tool", "mocha;vitest"),
    "Keycloak": ("Security Tool", "keycloak"),
    "ISO 27001": ("Security Tool", "iso 27001;iso/iec 27001;iso27001"),
    "Crashlytics": ("Monitoring Tool", "crashlytics;firebase crashlytics"),
    "PRTG": ("Monitoring Tool", "prtg"),
    "Phabricator": ("Project Management Tool", "phabricator"),
    "Pivotal Tracker": ("Project Management Tool", "pivotal tracker"),
    "SharePoint": ("Office Tool", "sharepoint;sharepoint server"),
    "Pegasystems": ("ERP & CRM Platform", "pegasystems;pega;pega prpc"),
    "Klipfolio": ("BI & Visualization Tool", "klipfolio"),
    "Redash": ("BI & Visualization Tool", "redash"),
    "Amplitude": ("BI & Visualization Tool", "amplitude"),
    "SmartPLS": ("Data Analytics", "smartpls"),
    "Dask": ("Big Data & Pipeline Tool", "dask"),
    "Apache Impala": ("Big Data & Pipeline Tool", "impala;apache impala"),
    "Apache Pig": ("Big Data & Pipeline Tool", "apache pig"),
    "Dataform": ("Big Data & Pipeline Tool", "dataform"),
    "Microsoft Fabric": ("Big Data & Pipeline Tool", "microsoft fabric"),
    "Azure Synapse": ("Big Data & Pipeline Tool", "azure synapse;azura synapse;synapse analytics"),
    "Amazon Kinesis": ("Big Data & Pipeline Tool", "kinesis;amazon kinesis"),
    "Streamlit": ("ML Library", "streamlit"),
    "MLflow": ("ML Library", "mlflow"),
    "Gemini": ("ML Library", "gemini;google gemini"),
    "Llama": ("ML Library", "llama;llama 2;llama 3"),
    "DeepSeek": ("ML Library", "deepseek"),
    "BERT": ("ML Library", "bert"),
}

# Alias tambahan untuk entri lama (typo, artefak scraping huruf terpisah, nama turunan).
ADD_ALIASES = {
    "REST API": "representational state transfer;rest a pls;rest a pis",
    "GraphQL": "graphsql",
    "SOAP": "soa p",
    "XML": "xm l",
    "JSON": "jso n",
    "Java": "jav a;jsp;js p;servlet;servlets;java server pages",
    ".NET": "ne t;linq;language integrated query",
    "ABAP": "bapi;ooabap;oo abap;sapscript;smartforms",
    "SAP": "sap mm;sap netweaver;netweaver;sap material management",
    "Bootstrap": "boostrap",
    "Sass": "sc sas;scsss",
    "Hibernate": "hibernete;jpa;jakarta persistence;java persistence api",
    "C": "embedded c",
    "R": "r language",
    "SPSS": "amos;spss amos",
    "Microsoft Excel": "pivot table;pivot tables;pivottable;power query;power pivot",
    "Google Sheets": "google spreadsheet",
    "Qlik": "qlickview",
    "Unix": "aix;ai x;bsd;freebsd;berkeley software distribution",
    "macOS": "ma c os",
    "IBM Db2": "d b2",
    "CodeIgniter": "c i framework;ci framework",
    "MongoDB": "mongo d b",
    "Swift": "rxswift",
}

# Alias generik yang dihapus: "spreadsheet" bukan nama alat spesifik (bisa Excel atau Sheets).
REMOVE_ALIASES = {"Google Sheets": {"spreadsheet", "spreadsheets"}}


def main() -> None:
    with PATH.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    fields = list(rows[0])
    by_name = {row["name"]: row for row in rows}
    for name, extra in ADD_ALIASES.items():
        row = by_name[name]
        current = [a for a in row["aliases"].split(";") if a]
        row["aliases"] = ";".join(current + [a for a in extra.split(";") if a not in current])
    for name, removed in REMOVE_ALIASES.items():
        row = by_name[name]
        row["aliases"] = ";".join(a for a in row["aliases"].split(";") if a and a not in removed)
    added = 0
    for name, (category, aliases) in NEW.items():
        if name not in by_name:
            rows.append({"name": name, "category": category, "aliases": aliases, "short_aliases": ""})
            added += 1
    with PATH.open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    print(f"teknologi baru: {added}; total: {len(rows)}; entri dengan alias tambahan: {len(ADD_ALIASES)}")


if __name__ == "__main__":
    main()
