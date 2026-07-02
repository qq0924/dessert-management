package com.dessert.controller;

import com.dessert.entity.Category;
import com.dessert.service.CategoryService;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

/**
 * 分类管理控制器 —— 仅 ROLE_admin 可访问
 */
@Controller
@RequestMapping("/category")
public class CategoryController {

    @Autowired
    private CategoryService categoryService;

    /** 分类列表 */
    @GetMapping("/list")
    public String list(Model model) {
        model.addAttribute("categories", categoryService.getAll());
        model.addAttribute("cacheStatus", categoryService.getCacheStatus());
        return "category/list";
    }

    /** 处理添加 */
    @PostMapping("/add")
    public String add(@RequestParam String name,
                      @RequestParam(required = false) String descp,
                      RedirectAttributes redirectAttributes) {
        Category category = new Category();
        category.setName(name);
        category.setDescp(descp);
        categoryService.add(category);
        redirectAttributes.addFlashAttribute("message", "✅ 分类添加成功！");
        return "redirect:/category/list";
    }

    /** 处理编辑 */
    @PostMapping("/edit/{id}")
    public String edit(@PathVariable Long id,
                       @RequestParam String name,
                       @RequestParam(required = false) String descp,
                       RedirectAttributes redirectAttributes) {
        Category category = new Category();
        category.setId(id.intValue());
        category.setName(name);
        category.setDescp(descp);
        categoryService.update(category);
        redirectAttributes.addFlashAttribute("message", "✅ 分类更新成功！");
        return "redirect:/category/list";
    }

    /** 删除分类 */
    @GetMapping("/delete/{id}")
    public String delete(@PathVariable Long id, RedirectAttributes redirectAttributes) {
        categoryService.delete(id);
        redirectAttributes.addFlashAttribute("message", "🗑️ 分类已删除");
        return "redirect:/category/list";
    }
}