# PDFMathTranslate - MTranServer 版本

基于 [PDFMathTranslate](https://github.com/Byaidu/PDFMathTranslate) 原项目，添加了 [MTranServer](https://github.com/xxnuo/MTranServer) 翻译服务支持。

## 新增功能

✨ 支持使用 MTranServer 作为翻译后端，可以自建翻译服务器，提供更稳定和可控的翻译体验。

## 使用方法

### 安装

```bash
uv run pdf2zh -i
```

### 使用 MTranServer 翻译

```bash
# 设置 MTranServer 端点
export MTRANSSERVER_ENDPOINT=http://localhost:8989

# 可选：设置 API Key
export MTRANSSERVER_API_KEY=your-api-key

# 执行翻译
uv run pdf2zh document.pdf -s mtransserver
```

### GUI 模式

```bash
uv run pdf2zh -i
```

在界面中选择 `mtransserver` 作为翻译服务。

## MTranServer 配置

MTranServer 是一个自建翻译服务器，支持多种翻译引擎。详见：https://github.com/xxnuo/MTranServer

环境变量：
- `MTRANSSERVER_ENDPOINT`: MTranServer 服务地址（默认：`http://localhost:8989`）
- `MTRANSSERVER_API_KEY`: API 密钥（可选）

## 原项目文档

完整功能和使用说明请参考：
- [中文文档](docs/README_zh-CN.md)
- [English Documentation](https://github.com/Byaidu/PDFMathTranslate)

## 致谢

- 原项目：[PDFMathTranslate](https://github.com/Byaidu/PDFMathTranslate)
- 翻译服务：[MTranServer](https://github.com/xxnuo/MTranServer)
