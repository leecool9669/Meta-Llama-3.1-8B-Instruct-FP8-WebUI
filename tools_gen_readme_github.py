import base64
from pathlib import Path


def img_tag(path: str, alt: str, max_width_px: int | None = None) -> str:
    b = base64.b64encode(Path(path).read_bytes()).decode("ascii")
    style = (
        f"max-width:{max_width_px}px;width:100%;height:auto;"
        if max_width_px
        else "max-width:100%;height:auto;"
    )
    return f'<p><img alt="{alt}" src="data:image/png;base64,{b}" style="{style}"></p>'


def main() -> None:
    src_path = Path("template/README.md")
    out_path = Path("template/README_github.md")

    text = src_path.read_text(encoding="utf-8")

    # 说明：GitHub API 上传二进制图片不便，此处仅内嵌关键的 WebUI 首页截图与缩略图，
    #      模型页面“整页长图”在本地 `template/` 中保留为 PNG 文件。
    text = text.replace(
        "![模型页面整页截图](./hf_model_page_full.png)",
        "（模型页面整页长图已在本地 template 目录留存，GitHub 端为控制文档体积不内嵌。）",
    )

    text = text.replace(
        "![模型社交缩略图](./assets/model_social_thumbnail.png)",
        img_tag("template/assets/model_social_thumbnail.png", "模型社交缩略图", max_width_px=640),
    )

    text = text.replace(
        "![WebUI 首页截图](./assets/webui_home.png)",
        img_tag("template/assets/webui_home.png", "WebUI 首页截图"),
    )

    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path}")


if __name__ == "__main__":
    main()
