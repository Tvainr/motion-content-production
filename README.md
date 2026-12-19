# 动效内容制作 · Motion Content Production

一个 Codex Skill，把动效参考整理成可操作的示例、复刻文章和短视频。可以执行完整流程，也可以只生成预览、文章、视频、旁白或封面。

| 交付物 | 默认内容 |
| --- | --- |
| 文章与预览 | 可操作的本地示例、中英文复刻提示词、可运行的 Web 源码。按需提供其他平台的实现 |
| 短视频 | 30–40 秒、1080×1920、30 fps 的竖屏 MP4 |
| 旁白 | 分镜和可直接朗读的台词。收到配音后按原速对齐 |
| 社交封面 | 1080×1440 PNG，可采用自己提供的 Logo 和视觉素材 |

## 安装

在 Codex 中说：

> 使用 skill-installer，从 Tvainr/motion-content-production 安装 skills/motion-content-production。

也可以克隆仓库，将 `skills/motion-content-production` 目录复制到自己的 Codex Skills 目录（默认是 `~/.codex/skills/`）。已有同名 Skill 时，先对比差异再替换。

## 使用

> 用 $motion-content-production，根据这段录屏复刻动效，做一个可操作的本地预览。

> 用 $motion-content-production，把这个案例整理成复刻文章、35 秒短视频、旁白稿和封面。

输入可以是视频、图片加交互说明、已有代码或可访问的设计链接。接入现有站点时，提供目标 checkout 或现有文章模板。没有站点时，Skill 可以交付独立示例和 Markdown 文章。Logo、字体、音乐和项目示例由使用者按需提供。

视频渲染可以使用 Node.js、Remotion 和 FFmpeg。文件规格检查需要 Python 3，检查视频时还需要 `ffprobe`。具体实现依赖 Codex 当前可以访问的工具与文件。

## 自定义

| 文件 | 内容 |
| --- | --- |
| [SKILL.md](skills/motion-content-production/SKILL.md) | 使用范围、制作流程和交付检查 |
| [article.md](skills/motion-content-production/references/article.md) | 复刻文章、提示词与源码 |
| [video-and-narration.md](skills/motion-content-production/references/video-and-narration.md) | 分镜、旁白和导出 |
| [cover.md](skills/motion-content-production/references/cover.md) | 封面排版和素材替换 |
| [project-integration.md](skills/motion-content-production/references/project-integration.md) | 如何接入自己的项目 |

## 文件规格检查

```sh
python3 skills/motion-content-production/scripts/verify_delivery.py \
  --video path/to/video.mp4 \
  --cover path/to/cover.png \
  --article path/to/article.md \
  --narration path/to/narration.txt
```

可以只传要检查的文件。脚本检查格式、时长、尺寸、帧率和文本是否存在。画面、音画同步和项目接入需要单独验收。
