package com.dessert.controller;

import org.springframework.stereotype.Controller;
import org.springframework.web.bind.annotation.GetMapping;

/**
 * 主页控制器 —— 处理页面跳转
 */
@Controller
public class HomeController {

    /** 伪单页应用框架 —— 主框架页（iframe） */
    @GetMapping({"/", "/index"})
    public String index() {
        return "Index";
    }

    /** iframe 内嵌默认欢迎页 */
    @GetMapping("/welcome")
    public String welcome() {
        return "Welcome";
    }

    /** 自定义登录页 */
    @GetMapping("/login")
    public String login() {
        return "Login";
    }

    /** 403 禁止访问页 */
    @GetMapping("/error/403")
    public String accessDenied() {
        return "error/403";
    }
}