#!/usr/bin/env python3
"""
一键生成 4 台仪器独立 300 DPI 打印塑封贴纸 + 1 张实验室总入口贴纸
安装依赖：pip install "qrcode[pil]" pillow
使用方法：python scripts/make_all_qr_posters.py "https://你的部署网址"
"""
import sys
from pathlib import Path

try:
    import qrcode
    from PIL import Image, ImageDraw, ImageFont
except ImportError:
    print('[错误] 请先安装依赖：pip install "qrcode[pil]" pillow')
    sys.exit(1)

POSTERS = [
    {
        "query": "?inst=lrk-wh802l",
        "title": "LRK-WH802L 沥青无核密度仪",
        "warn": "⚠ 测试开始后绝对不能触摸仪器，防止电磁场受扰！",
        "std": "依据：《公路路基路面现场测试规程》JTG 3450—2019 (T 0925)",
        "footer": "标准块核验 · 混合料参数输入 · 五点梅花实测 · 使用后干布擦净",
        "out": "贴纸1_LRK-WH802L无核密度仪.png",
    },
    {
        "query": "?inst=syd-2801f",
        "title": "SYD-2801F 针入度试验器",
        "warn": "⚠ 试验前务必调平水准泡，每次测试后擦净标准针！",
        "std": "依据：《公路工程沥青及沥青混合料试验规程》JTG E20—2011 (T 0604)",
        "footer": "标准条件：25℃ · 100g 荷载 · 5.0s · 点距≥10mm · 三点平行测试",
        "out": "贴纸2_SYD-2801F针入度试验器.png",
    },
    {
        "query": "?inst=bm-x5",
        "title": "BM-X5 数显摆式摩擦系数测定仪",
        "warn": "⚠ 每次摆测前必须充分洒水，并核定 126mm 滑动长度！",
        "std": "依据：《公路路基路面现场测试规程》JTG 3450—2019 (T 0964)",
        "footer": "连测 5 次（极差≤3 BPN），摆回时及时接住防止摔伤橡胶片",
        "out": "贴纸3_BM-X5摆式摩擦系数测定仪.png",
    },
    {
        "query": "?inst=syd-2806f",
        "title": "SYD-2806F 沥青软化点试验器",
        "warn": "⚠ 加热时必须开启磁力搅拌，≤80℃用水浴、>80℃用甘油！",
        "std": "依据：《公路工程沥青及沥青混合料试验规程》JTG E20—2011 (T 0606)",
        "footer": "保温 15min · 控温 5.0±0.5℃/min · 双球触底取均值修约至 0.5℃",
        "out": "贴纸4_SYD-2806F沥青软化点试验器.png",
    },
    {
        "query": "",
        "title": "道路工程实验室 · 四台仪器 3D 实训",
        "warn": "无核密度仪 · 针入度仪 · 摆式摩擦仪 · 软化点仪",
        "std": "高精度 3D 分镜教学 · 真人语音 · 1:1 仿真 · 实操考核 · 操作手册",
        "footer": "可贴于实验室墙面或公告栏，微信扫码一站式预习与考核",
        "out": "贴纸0_实验室四台仪器总入口.png",
    },
]


def load_cn_font(size: int):
    for path in [
        "C:/Windows/Fonts/msyhbd.ttc",
        "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "/System/Library/Fonts/PingFang.ttc",
        "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc",
    ]:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def make_one(base_url: str, cfg: dict, out_dir: Path) -> None:
    url = base_url.rstrip("/") + "/" + cfg["query"]
    W, H = 900, 1220
    img = Image.new("RGB", (W, H), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, W, 190], fill="#0F3D6E")
    draw.text((W // 2, 72), cfg["title"], fill="#FFFFFF", font=load_cn_font(42), anchor="mm")
    draw.text((W // 2, 138), "微信扫码：3D 教学视频 · 真机仿真 · 实操考核 · 操作手册", fill="#DCEBFA", font=load_cn_font(26), anchor="mm")

    is_portal = cfg["query"] == ""
    box_fill = "#EFF6FF" if is_portal else "#FFF1F0"
    box_line = "#1D4ED8" if is_portal else "#D93025"
    txt_col = "#1E3A8A" if is_portal else "#C5221F"
    draw.rounded_rectangle([46, 225, W - 46, 315], radius=16, fill=box_fill, outline=box_line, width=4)
    draw.text((W // 2, 270), cfg["warn"], fill=txt_col, font=load_cn_font(27), anchor="mm")

    qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=14, border=2)
    qr.add_data(url)
    qr.make(fit=True)
    qr_img = qr.make_image(fill_color="#111827", back_color="#FFFFFF").convert("RGB").resize((540, 540), Image.Resampling.NEAREST)
    qx, qy = (W - 540) // 2, 355
    draw.rounded_rectangle([qx - 22, qy - 22, qx + 562, qy + 562], radius=24, fill="#FFFFFF", outline="#CBD5E1", width=4)
    img.paste(qr_img, (qx, qy))

    draw.text((W // 2, 965), "请使用【微信扫一扫】打开，并调大手机媒体音量", fill="#0F172A", font=load_cn_font(27), anchor="mm")
    draw.text((W // 2, 1020), cfg["std"], fill="#475569", font=load_cn_font(21), anchor="mm")
    draw.text((W // 2, 1075), cfg["footer"], fill="#475569", font=load_cn_font(21), anchor="mm")
    draw.text((W // 2, 1155), url[:72], fill="#94A3B8", font=load_cn_font(20), anchor="mm")

    out_path = out_dir / cfg["out"]
    img.save(out_path, dpi=(300, 300))
    print(f"[完成] {out_path}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print('用法: python scripts/make_all_qr_posters.py "https://你的部署网址"')
        sys.exit(1)
    out_dir = Path("qr_posters")
    out_dir.mkdir(exist_ok=True)
    for item in POSTERS:
        make_one(sys.argv[1], item, out_dir)
    print(f"\n全部 5 张 300 DPI 贴纸已生成至 {out_dir.resolve()}。")
