import json
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent


def load_json_no_duplicates(path: Path) -> dict:
    def check_duplicates(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate JSON key '{key}' in {path}")
            result[key] = value
        return result

    with path.open("r", encoding="utf-8") as f:
        return json.load(f, object_pairs_hook=check_duplicates)


def build_content_types() -> str:
    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
        '  <Default Extension="json" ContentType="application/json"/>\n'
        '  <Default Extension="md" ContentType="text/markdown"/>\n'
        '  <Default Extension="vsixmanifest" ContentType="text/xml"/>\n'
        '  <Override PartName="/extension/LICENSE" ContentType="text/plain"/>\n'
        '</Types>\n'
    )


def build_vsix_manifest(pkg: dict) -> str:
    name = escape(pkg["name"])
    version = escape(pkg["version"])
    publisher = escape(pkg["publisher"])
    display_name = escape(pkg.get("displayName", pkg["name"]))
    description = escape(pkg.get("description", ""))
    tags = escape(",".join(["theme", "color-theme"] + pkg.get("keywords", [])))
    categories = escape(",".join(pkg.get("categories", ["Themes"])))
    engine = escape(pkg.get("engines", {}).get("vscode", "^1.70.0"))
    repo_url = pkg.get("repository", {}).get("url", "")
    repo_prop = (
        f'      <Property Id="Microsoft.VisualStudio.Services.Links.Source" Value="{escape(repo_url)}" />\n'
        f'      <Property Id="Microsoft.VisualStudio.Services.Links.Repository" Value="{escape(repo_url)}" />\n'
        if repo_url
        else ""
    )

    return (
        '<?xml version="1.0" encoding="utf-8"?>\n'
        '<PackageManifest Version="2.0.0"'
        ' xmlns="http://schemas.microsoft.com/developer/vsx-schema/2011"'
        ' xmlns:d="http://schemas.microsoft.com/developer/vsx-schema-design/2011">\n'
        '  <Metadata>\n'
        f'    <Identity Language="en-US" Id="{name}" Version="{version}" Publisher="{publisher}" />\n'
        f'    <DisplayName>{display_name}</DisplayName>\n'
        f'    <Description xml:space="preserve">{description}</Description>\n'
        f'    <Tags>{tags}</Tags>\n'
        f'    <Categories>{categories}</Categories>\n'
        '    <GalleryFlags>Public</GalleryFlags>\n'
        '    <Properties>\n'
        f'      <Property Id="Microsoft.VisualStudio.Code.Engine" Value="{engine}" />\n'
        '      <Property Id="Microsoft.VisualStudio.Code.ExtensionDependencies" Value="" />\n'
        '      <Property Id="Microsoft.VisualStudio.Code.ExtensionPack" Value="" />\n'
        '      <Property Id="Microsoft.VisualStudio.Code.ExtensionKind" Value="ui,workspace,web" />\n'
        '      <Property Id="Microsoft.VisualStudio.Code.LocalizedLanguages" Value="" />\n'
        f'{repo_prop}'
        '    </Properties>\n'
        '  </Metadata>\n'
        '  <Installation>\n'
        '    <InstallationTarget Id="Microsoft.VisualStudio.Code"/>\n'
        '  </Installation>\n'
        '  <Dependencies/>\n'
        '  <Assets>\n'
        '    <Asset Type="Microsoft.VisualStudio.Code.Manifest" Path="extension/package.json" Addressable="true" />\n'
        '    <Asset Type="Microsoft.VisualStudio.Services.Content.Details" Path="extension/README.md" Addressable="true" />\n'
        '    <Asset Type="Microsoft.VisualStudio.Services.Content.License" Path="extension/LICENSE" Addressable="true" />\n'
        '  </Assets>\n'
        '</PackageManifest>\n'
    )


def main() -> None:
    pkg_path = ROOT / "package.json"
    pkg = load_json_no_duplicates(pkg_path)

    theme_files = []
    for theme in pkg.get("contributes", {}).get("themes", []):
        rel_path = Path(theme["path"])
        abs_path = (ROOT / rel_path).resolve()
        if not abs_path.is_file():
            raise FileNotFoundError(f"Theme file not found: {abs_path}")
        load_json_no_duplicates(abs_path)
        rel_posix = rel_path.as_posix()
        if rel_posix.startswith("./"):
            rel_posix = rel_posix[2:]
        theme_files.append((abs_path, f"extension/{rel_posix}"))

    out_path = ROOT / f"{pkg['name']}-{pkg['version']}.vsix"
    with zipfile.ZipFile(out_path, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml", build_content_types().encode("utf-8"))
        zf.writestr("extension.vsixmanifest", build_vsix_manifest(pkg).encode("utf-8"))
        zf.write(pkg_path, "extension/package.json")
        zf.write(ROOT / "README.md", "extension/README.md")
        zf.write(ROOT / "LICENSE", "extension/LICENSE")
        for abs_path, arcname in theme_files:
            zf.write(abs_path, arcname)

    with zipfile.ZipFile(out_path, "r") as zf:
        names = zf.namelist()

    print(f"Built: {out_path} ({out_path.stat().st_size} bytes)")
    for item in names:
        print(f"  - {item}")


if __name__ == "__main__":
    main()
