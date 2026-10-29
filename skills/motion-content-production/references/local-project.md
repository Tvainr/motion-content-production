# 目标项目发现与接入

从当前任务的项目、用户提供的目录或已附着 checkout 定位，不依赖作者电脑的绝对路径。先看 AGENTS.md、Git 状态、项目脚本和模板，保留不相关草稿，只在实际目标 checkout 中操作。

## 项目发现

1. 在当前项目搜索 `manual-content.mjs`、`motion-runtime.mjs`、`*-article.mjs`，识别已有 NorthStar 动效模板。
2. 若当前不是目标项目，查用户明确提供的路径或任务附件；确实缺少项目时问目标目录。其余独立预览、文章稿、视频和封面可继续，但必须说明文章尚未集成。
3. 需要视频模板时查看用户提供的已有工程，或者依据参考成片新建独立 Remotion 工程。不递归扫描整个个人目录，不假定作者旧工程存在。

## NorthStar 知识库

目前模板的主要入口在 `reader-preview/`，使用前核对实际实现：

- `manual-content.mjs`：文章注册、动效顺序、日期/新增提醒；新文章放首位，保留旧文章顺序。
- `*-article.mjs`：文章与中英文提示词，已有 `flip-wave-article.mjs` 可作案例参考。
- `motion-runtime.mjs`：按当前预览懒加载 JS/CSS，挂载/释放，不同时运行全部动效。
- `app.js`：预览类型、文章块与源码操作，必须接入对应分支。
- `motion-viewport.css`、`carousel-preview.css`、`motion-controls.js`：共享尺寸、播放器与 36px 按钮。
- `<effect>-preview.js`/`.css`、`<effect>-timeline.js`：本期效果、状态/时间轴。
- `build-<effect>-source.mjs`：从实际预览生成可复制源码。
- `private/motion-source/`、`api/_motion-*-source-code.js`：完整源码，仅服务端使用。
- `<effect>-source-preview.mjs`：公开前 20 行摘要。
- `api/_motion-source.js`：支持的文章/平台及鉴权后读取逻辑。
- `dev-server.js` 与实际部署路由：资源允许路径、完整源码保护。

读相关现有测试，如 `motion-source-access.test.js`、`motion-runtime.test.mjs`、`motion-new.test.js`、`motion-library.test.js`、`manual-content.test.mjs` 与对应效果测试，按必要性补回归。

从实际 `package.json` 读取生成/检查命令。已有模板常提供 `npm run check`、`npm test`、`npm run build`；源码生成可能更新多文件，核对 diff，仅保留本次相关修改。提交/推送/迁移不属于默认制作步骤。

集成要检查文章注册、动态预览、样式允许路径、源码生成/API 白名单。只写完 MD 不代表文章已在知识库可读。

## 视频工程

新案例建立独立目录，按当前可用 Remotion 技能组织：主时间线、五段场景、本期效果组件、纯播放器及本地媒体。可以复用已验证工程结构，不能原样把霓虹卡片组件套到其他动效。

不复制 node_modules、.git、缓存、历史输出或账号配置。先检查可用端口，不覆盖其他服务。来自真实系统的光标素材如需重新导出，只读取图形资源，不自动操控鼠标。

## Skill 自带素材

- `assets/approved-cover.png`：用户确认的封面原图。
- `assets/northstar-logo.svg`：现有品牌原始黑色矢量路径。
- `assets/approved-motion-example.mp4`：用户最终约 33 秒成片。

它们是本系列的风格参考，不是所有新案例的素材库。额外的本机路径可记在不提交的 `*.local.md` 中；不上传令牌、个人目录、浏览器状态或环境文件。
