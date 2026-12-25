# FengLedger · 本地账本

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
