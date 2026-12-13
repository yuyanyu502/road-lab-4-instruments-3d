# 道路工程实验室 · 四台仪器高精度 3D 扫码实训平台执行需求文档（给 Dots）

## 1. 项目总览
本项目将实验室 4 台核心仪器整合为**单站点四合一手机端高精度 3D 扫码实训平台**，统一通过 URL 参数（`?inst=...`）直达对应仪器，并支持顶部四标签自由切换：

| URL 参数 | 仪器型号与名称 | 执行规程 | MP3 配音 | 3D 精修亮点 |
| :--- | :--- | :--- | :---: | :--- |
| `?inst=lrk-wh802l` | **LRK-WH802L 沥青无核密度仪** | JTG 3450—2019 (T 0925) | 16 条 | 实时绿底 3D LCD、立体按键下陷、青色电磁波扫描、3D 手掌误触红警、梅花五点标记 |
| `?inst=syd-2801f` | **SYD-2801F 针入度试验器** | JTG E20—2011 (T 0604) | 10 条 | 黑底白格台面、圆形水准泡居中、鹅颈暖黄光锥、微距液面针尖倒影、5s 贯入 |
| `?inst=bm-x5` | **BM-X5 数显摆式摩擦系数测定仪** | JTG 3450—2019 (T 0964) | 10 条 | 芥末黄主机、蓝底 3D LCD、126mm 红刻线标尺微距、喷水雾化粒子、摆臂扫过 |
| `?inst=syd-2806f` | **SYD-2806F 沥青软化点试验器** | JTG E20—2011 (T 0606) | 8 条 | 高硼硅刻度烧杯、磁力搅拌子旋转、加热微气泡、LatheGeometry 黑色沥青拉丝落球至 25.4mm |

核心工程设计：
- **国内微信零延迟、零 CDN 卡顿**：Three.js (`libs/three.min.js`) 与全部 44 条 MP3 语音均本地托管随仓库一起部署，不依赖海外 CDN，也不依赖微信屏蔽的系统语音朗读（TTS）。
- **单页四合一闭环**：每台仪器均包含 `3D教学（自动分镜运镜 + 同步配音）/ 真机仿真（1:1实体面板联动3D）/ 5关实操考核与截图凭证 / 可打印A4图文手册与自动计算记录表`。

---

## 2. 目录结构
```text
road-lab-4-instruments-3d/
├── index.html                        # 四合一高精度 3D 主程序（支持 ?inst= 参数直达）
├── PROJECT_SPEC.md                   # 本文档（执行规范与验收清单）
├── README.md                         # 简要说明
├── .gitignore                        # 忽略临时缓存
├── libs/
│   └── three.min.js                  # [脚本下载] 本地化 Three.js r128 引擎
├── audio/
│   ├── lrk-wh802l/                   # [脚本生成] s01.mp3 ~ s16.mp3 (16条)
│   ├── syd-2801f/                    # [脚本生成] s01.mp3 ~ s10.mp3 (10条)
│   ├── bm-x5/                        # [脚本生成] s01.mp3 ~ s10.mp3 (10条)
│   └── syd-2806f/                    # [脚本生成] s01.mp3 ~ s08.mp3 (8条)
└── scripts/
    ├── all_audio_scripts.json        # 4台仪器共44步旁白、分镜与动作数据源
    ├── fetch_threejs.py              # 下载 Three.js r128 至 libs/three.min.js
    ├── generate_all_audio.py         # Edge-TTS 批量生成 44 条中文 MP3 配音
    ├── setup_all.py                  # 一键执行 fetch_threejs + generate_all_audio
    └── make_all_qr_posters.py        # 一键生成 5 张 300 DPI 打印塑封贴纸 PNG
```

---

## 3. 自动化执行步骤（请按顺序执行）

### 第 1 步：安装 Python 依赖（Windows）
```bash
pip install edge-tts "qrcode[pil]" pillow
```

### 第 2 步：一键准备本地 3D 引擎与全部 44 条中文 MP3 配音
```bash
python scripts/setup_all.py
```
- 如需换女声可单独执行：
  ```bash
  python scripts/generate_all_audio.py --voice zh-CN-XiaoxiaoNeural --force
  ```
- **验收标准**：
  1. `libs/three.min.js` 存在且体积约 580 KB～620 KB；
  2. `audio/lrk-wh802l/`（16个）、`audio/syd-2801f/`（10个）、`audio/bm-x5/`（10个）、`audio/syd-2806f/`（8个）共计 **44 个 MP3**，均大于 10 KB。

### 第 3 步：本地 HTTP 服务验收
> **注意**：不要直接双击用 `file://` 打开，需通过 HTTP 服务验证音频与脚本加载。

```bash
python -m http.server 8000
```
用浏览器访问 `http://localhost:8000`（建议 F12 切手机竖屏 `390×844`），并分别测试直达参数：
- `http://localhost:8000/?inst=lrk-wh802l`
- `http://localhost:8000/?inst=syd-2801f`
- `http://localhost:8000/?inst=bm-x5`
- `http://localhost:8000/?inst=syd-2806f`

核对项：
1. **3D 舞台流畅渲染**：单指/鼠标可 360° 旋转、双指/滚轮可缩放，点击右上角 `全景 / 特写 / ⛶ 大屏` 正常切换；无控制台报错。
2. **MP3 语音与 3D 运镜双同步**：每台仪器点击“▶ 开始播放”，清晰听到人声讲解（无黄色未检测到 MP3 提示），且语音完全读完 + 动作完成后再切下一步。
3. **1:1 仿真联动**：按下方实体面板按键，上方 3D 模型和 3D LCD 贴图实时同步响应（电磁波、误触手掌、针入度倒影贯入、摆式仪喷水摆动、软化点拉丝落球）。
4. **考核凭证与手册打印**：完成 5 关考核正常弹出凭证卡片；图文手册数据记录表可自动计算并正常触发打印。

### 第 4 步：推送至 GitHub 并部署公网 HTTPS 网址
```bash
git init
git add index.html README.md PROJECT_SPEC.md .gitignore libs/ audio/ scripts/
git commit -m "feat: deploy 4 road engineering lab instruments 3D tutorial platform"
git branch -M main
git remote add origin <你的GitHub仓库地址>
git push -u origin main
```
**托管部署建议（二选一）**：
- **推荐（国内微信扫码秒开）**：在 **腾讯云 EdgeOne Pages** 或 **阿里云 ESA Pages** 导入该 GitHub 仓库，静态根目录直接部署（Build Command 留空，Output Directory 填 `.`），即可获得国内高速 `https://...` 域名。
- **备用（GitHub Pages）**：仓库设为 Public → `Settings -> Pages` → Source 选 `Deploy from a branch`，Branch 选 `main` / `/(root)` 保存。

### 第 5 步：微信无代理实测并一键生成 5 张 300 DPI 打印贴纸
1. 手机关闭代理后，微信扫/点开部署好的网址，抽检四台仪器 3D 渲染和 MP3 语音播放流畅。
2. 运行制码脚本（将网址替换为实际公网域名）：
   ```bash
   python scripts/make_all_qr_posters.py "https://你的实际部署网址"
   ```
3. `qr_posters/` 目录下将生成 5 张 300 DPI 高清 PNG 贴纸（4 张单台仪器贴箱专用码 + 1 张实验室总入口码），打印塑封即可张贴使用。
