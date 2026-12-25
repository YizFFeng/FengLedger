# FengLedger · 本地账本

**© 2026 [jufeng121](https://github.com/jufeng121) · [Personal NC-SA 1.0](LICENSE) · 未经书面许可禁止商用**

原创部分可免费用于非商业用途，允许学习、修改和免费分享。分发改版须保留署名、标明修改、公开完整对应源码并沿用相同许可。商业授权可通过本仓库联系作者。

Non-commercial use only. Credit the author, identify changes and publish corresponding source under the same terms when sharing modifications.

pywebview 适用 BSD-3-Clause，pythonnet 和 Bottle 适用 MIT。WebView2 遵循 Microsoft 条款，Python、PyInstaller 及其他运行组件各自保留原许可。

## [下载发行版](https://github.com/jufeng121/FengLedger/releases/latest)

选择 **FengLedger.exe**。将程序放在可写的独立文件夹，安装 Microsoft Edge WebView2 Runtime 后双击运行。先选择收支类型、填写金额和分类并保存，再到图表查看汇总。更新前备份同目录的账本数据.json。

Windows 单机记账工具，支持收支分类、多个账户、预算、图表和 JSON 备份。

## 构建

安装 Python 3 和 Microsoft Edge WebView2 Runtime，在项目根目录执行以下命令。

~~~powershell
python -m pip install -r requirements.txt
python build.py
~~~

打包后运行 dist/账本.exe。构建脚本会将记账本.html 临时复制为 app.html，供启动器加载。

## 数据

桌面版优先将数据保存在可执行文件旁的账本数据.json 文件中。浏览器版使用独立的浏览器存储。请单独备份账目，导入备份会替换当前数据。自测会写入测试数据，请在没有真实账本的独立目录中测试。
