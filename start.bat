@echo off
chcp 65001 >nul
echo ========================================
echo   智慧商品信息管理系统 - 启动脚本
echo ========================================
echo.
echo   当前模式：MySQL 数据库
echo   请先在 Navicat 中创建 smart_shop_mch 数据库并执行 sql/init.sql
echo.
echo   账号：admin / 123456（管理员）
echo         bob   / 123456（普通用户）
echo.
echo   访问地址：http://localhost:8080
echo ========================================
echo.

cd /d "%~dp0"

where mvn >nul 2>&1
if %ERRORLEVEL% equ 0 (
    echo 正在使用本地 Maven 启动...
    mvn spring-boot:run
) else if exist ".mvn\wrapper\maven-wrapper.jar" (
    echo 正在使用 Maven Wrapper 启动...
    java -cp ".mvn\wrapper\maven-wrapper.jar" org.apache.maven.wrapper.MavenWrapperMain spring-boot:run
) else (
    echo [错误] 未找到 Maven，请在 IDEA 中直接运行 DessertApplication.java
)

pause