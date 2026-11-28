# 空间后方交会实验室 V2

## 使用
1. 解压后打开 `index.html`。默认预置真实数据的14个像点，自动解算，无需后端。原图优先使用同目录 `EB-02-00761_0101_0061.JPG`；如无文件则尝试从 Hugging Face 在线加载。
2. 若网络无法加载，下载 [原始航片](https://huggingface.co/datasets/heig-vd-geo/scop-datasets/resolve/main/datasets/drone_heig_2019/images/EB-02-00761_0101_0061.JPG?download=true)，保留文件名置于 index.html 旁边，刷新页面；或点击“加载本地原图”。当前 ZIP 未包含原始 JPG（制作环境下载失败）。
3. 默认14点的编号叠加在原图上。可点击“导出已标注 PNG”保存图像；如跨域限制导致不能导出，先加载本地 JPG。`reference_overlay.svg` 是透明矢量标注层，不是航片。
4. 手动练习：点击“手动标注（清空）”，选右侧点号，点击航片标记；可缩放、滚动、撤销、清除当前点和打开参考点。标注完成后点击“用标注点解算”；至少4个点，建议6个以上且分布均匀。点击“恢复14个预标注点”一键恢复展示。像素表可导出 CSV。
5. 下方保留模拟数据、CSV 导入、内参和初值、三维摄影关系、外方位元素与残差。原图加载后3D像片自动贴图。切换真实案例使用“恢复14个预标注点”。

## 生成已标注的独立图片（可选）
安装 Pillow：`python -m pip install pillow`，然后运行 `python prepare_image.py`，脚本尝试下载并校验原图 SHA256，并在同目录生成 `HEIG-VD_0061_annotated.png`。也可先手动下载 JPG 后运行。网页本身无需 Python。

## GitHub Pages
将解压目录中的 `index.html` 和官方原始 JPG 上传到同一仓库目录（JPG 建议本地部署，避免外网不稳定）；其他文件可选。Settings → Pages → Deploy from a branch → main / root。网页不会把标注上传服务器。

## 数据、坐标与限制
HEIG-VD, Geomatics group (2026), HEIG-VD drone 2019 (Yverdon campus), https://huggingface.co/datasets/heig-vd-geo/scop-datasets/tree/main/datasets/drone_heig_2019 — CC BY 4.0 https://creativecommons.org/licenses/by/4.0/ 。`real_points.csv` 为 GCP_MN95.txt 与 gcp_obs.csv 的单张影像匹配子集；网页和导出图新增点号标注。原图尺寸 5472×3648；LV95 平面坐标、LN02 高程，单位 m。像点从左上角像素坐标转为中心化 x=u−2736, y=1824−v，f=10.6×5472/13.2≈4394.18 px。焦距与传感器尺寸为标称/近似参数，主点假定为中心，不含镜头畸变校正。旋转约定 R=Rx(ω)Ry(φ)Rz(κ)，地面→相机，相机观察−Z 方向；与 Metashape OPK 不可直接逐角比较。核心求解内部对地面坐标中心化、尺度归一化，并以近垂直摄影平面相似关系估计航向初值。数值残差不等同于绝对定位精度。原始影像未能下载，未做实景目标视觉核对；本地加载、点击与导出功能用同尺寸测试图验证（测试图未包含）。

## 测试
`node test.js`：真实14点数据收敛6次，RMSE 1.323513 px，最大残差2.285763 px；模拟数据无噪声 RMSE 3.28e−9 mm，含噪声 0.0152235 mm。浏览器测试默认点、原图失败提示、同尺寸本地图加载、手动标注、撤销、恢复、参考点、PNG 导出与模拟数据切换。
