# 神之源码 · The Source Code of God

一座像书一样打开的图书馆，一本几百年来没人读懂的禁书。黑客教会 AI 读出咒语，却没想过咒语会听谁的。

[观看公开版电影](media/film.mp4) · [下载可编辑 Blender 工程](scene/academy.blend) · [竖版海报](media/poster.png) · [三通道对照](media/pass_comparison.png)

![学院的五个方向与白模、线框、正交平面](media/survey.jpg)

## 影片

40 秒，1920 × 1080，原生 24 fps。前 840 帧由同一 Blender 场景的八台电影摄影机拍摄，末尾 120 帧为动态图形片名。公开版保留中文字幕、原创合成音乐与音效，省去 macOS 系统合成对白。原始逐帧缓存和工作日志未发布。

以南京大学仙林校区杜厦图书馆为原型，参考[实景照片](https://lib.nju.edu.cn/gytsg/xlxgjsgk/xlxgfm.htm)与[楼层平面图](https://lib.nju.edu.cn/gytsg/xlxgjsgk/xggnbj.htm)。三组体量、倾斜的立面、入口与水岸按比例目测重建。尖塔、远山和魔法装置属于虚构设计。本项目使用 Codex 辅助创作，与学校无官方关联。

## 打开场景

用 Blender 5.3.1 打开 [academy.blend](scene/academy.blend)。贴图已内嵌。第 53 帧看湖岸，第 302 帧看禁书，第 801 帧看天空法阵。场景使用 EEVEE，字幕与音轨独立后期合成。

| 集合 | 内容 |
| --- | --- |
| ARCHITECTURE | 三翼主体、拱窗、门廊、塔楼与屋脊 |
| LANDSCAPE / WATER | 双桥、林地、山脉与水面 |
| ALTAR / MAGIC | 禁书、烛台、符文圆环与眼形装置 |
| CHARACTERS | 灰袍守护者与黑客 |

## 从源码生成

在仓库根目录执行。以下命令面向 macOS，需将 Blender 可执行文件加入 PATH。重建会更新分镜配置，请在工作副本中运行。

```bash
mkdir -p scene/checkpoints previews assets/audio
blender -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 -P scripts/build_scene.py -- polish
```

新场景写入 scene/checkpoints/03_grade.blend。以下示例使用 Python 3.12 环境，从已打包工程输出第 302 帧及其几何通道。

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
blender -b --factory-startup --disable-autoexec -t 4 --python-exit-code 1 scene/academy.blend -P scripts/render.py -- --mode test --tag demo --width 1920 --samples 24 --frames 302
```

查看 previews/timing_demo/shot03。原始 EXR 储存浮点深度和世界空间 XYZ 法线。深度图近白远黑，各镜头范围见 config/depth.json。法线通过 0.5 × n + 0.5 映射，天空为黑色。两种数据均绕开 AgX。

可用 .venv/bin/python scripts/sound.py 生成合成分轨。排版工具读取 FONT_DIR 指定的系统字体目录，字体未随仓库分发。

## License

Original project code and artwork are released under the [MIT License](LICENSE). The eleven texture and sky files from [Poly Haven](https://polyhaven.com/license) retain their CC0 terms. See [asset credits and checksums](assets/sources.json). Reference photographs and system voices are excluded.
