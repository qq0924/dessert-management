package com.dessert.controller;

import com.dessert.entity.Product;
import com.dessert.service.CategoryService;
import com.dessert.service.DessertService;
import com.github.pagehelper.PageInfo;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.multipart.MultipartFile;
import org.springframework.web.servlet.mvc.support.RedirectAttributes;

import java.io.File;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.time.LocalDate;
import java.util.UUID;

/**
 * 商品控制器 —— PageHelper分页 + 多条件组合查询 + CRUD
 */
@Controller
@RequestMapping("/dessert")
public class DessertController {

    @Autowired
    private DessertService dessertService;

    @Autowired
    private CategoryService categoryService;

    /** 上传目录（相对于 static） */
    private static final String UPLOAD_DIR = "img";

    /** 解析图片URL：文件上传优先，否则用URL输入 */
    private String resolvePhotoUrl(MultipartFile file, String manualUrl) {
        // 1. 文件上传优先
        if (file != null && !file.isEmpty()) {
            return saveUploadedFile(file);
        }
        // 2. 手动输入URL
        if (manualUrl != null && !manualUrl.isBlank()) {
            return manualUrl.trim();
        }
        return null;
    }

    /** 保存上传文件到 static/img/，返回 /img/xxx.jpg */
    private String saveUploadedFile(MultipartFile file) {
        try {
            // 目标目录：项目根目录/src/main/resources/static/img/
            String projectRoot = System.getProperty("user.dir");
            Path uploadPath = Paths.get(projectRoot, "src", "main", "resources", "static", UPLOAD_DIR);
            Files.createDirectories(uploadPath);

            // 生成唯一文件名：uuid + 原始扩展名
            String originalName = file.getOriginalFilename();
            String ext = "";
            if (originalName != null && originalName.contains(".")) {
                ext = originalName.substring(originalName.lastIndexOf("."));
            }
            String newName = UUID.randomUUID().toString().substring(0, 8) + ext;
            Path destPath = uploadPath.resolve(newName);

            // 写入磁盘
            file.transferTo(destPath.toFile());

            return "/" + UPLOAD_DIR + "/" + newName;
        } catch (IOException e) {
            throw new RuntimeException("图片上传失败: " + e.getMessage(), e);
        }
    }

    /** 商品列表（仅上架） */
    @GetMapping("/list")
    public String list(@RequestParam(defaultValue = "1") int page,
                       @RequestParam(defaultValue = "5") int pageSize,
                       @RequestParam(required = false) String keyword,
                       @RequestParam(required = false) Long categoryId,
                       @RequestParam(required = false) Double minPrice,
                       @RequestParam(required = false) Double maxPrice,
                       Model model) {
        PageInfo<Product> pageInfo = dessertService.getPage(
                keyword, categoryId, minPrice, maxPrice, page, pageSize);
        model.addAttribute("products", pageInfo.getList());
        model.addAttribute("total", pageInfo.getTotal());
        model.addAttribute("page", page);
        model.addAttribute("pageSize", pageSize);
        model.addAttribute("keyword", keyword);
        model.addAttribute("categoryId", categoryId);
        model.addAttribute("minPrice", minPrice);
        model.addAttribute("maxPrice", maxPrice);
        model.addAttribute("totalPages", pageInfo.getPages());
        model.addAttribute("categories", categoryService.getAll());
        return "dessert/list";
    }

    /** 商品详情页 */
    @GetMapping("/detail/{id}")
    public String detail(@PathVariable Long id, Model model) {
        Product product = dessertService.getById(id);
        model.addAttribute("product", product);
        model.addAttribute("categories", categoryService.getAll());
        return "dessert/detail";
    }

    /** 切换上下架（管理员） */
    @GetMapping("/toggle/{id}")
    public String toggle(@PathVariable Long id, RedirectAttributes ra) {
        Product p = dessertService.getById(id);
        if (p != null) {
            dessertService.toggleSale(id, !p.getOnSale());
            ra.addFlashAttribute("message", p.getOnSale() ?
                    "📴 「" + p.getName() + "」已下架" :
                    "✨ 「" + p.getName() + "」已上架");
        }
        return "redirect:/dessert/list";
    }

    @GetMapping("/add")
    public String addPage(Model model) {
        model.addAttribute("categories", categoryService.getAll());
        return "dessert/add";
    }

    @PostMapping("/add")
    public String doAdd(@RequestParam String name,
                        @RequestParam Long categoryId,
                        @RequestParam Double price,
                        @RequestParam(required = false) MultipartFile photoFile,
                        @RequestParam(required = false) String photoUrl,
                        @RequestParam(required = false) String descp,
                        @RequestParam(required = false) String releaseDate,
                        RedirectAttributes ra) {
        Product p = new Product();
        p.setName(name);
        p.setCatId(categoryId.intValue());
        p.setPrice(price);
        p.setPhotoUrl(resolvePhotoUrl(photoFile, photoUrl));
        p.setDescp(descp);
        if (releaseDate != null && !releaseDate.isEmpty())
            p.setReleaseDate(LocalDate.parse(releaseDate));
        dessertService.add(p);
        ra.addFlashAttribute("message", "✨ 商品添加成功！");
        return "redirect:/dessert/list";
    }

    @GetMapping("/edit/{id}")
    public String editPage(@PathVariable Long id, Model model) {
        model.addAttribute("product", dessertService.getById(id));
        model.addAttribute("categories", categoryService.getAll());
        return "dessert/add";
    }

    @PostMapping("/edit/{id}")
    public String doEdit(@PathVariable Long id,
                         @RequestParam String name,
                         @RequestParam Long categoryId,
                         @RequestParam Double price,
                         @RequestParam(required = false) MultipartFile photoFile,
                         @RequestParam(required = false) String photoUrl,
                         @RequestParam(required = false) String descp,
                         @RequestParam(required = false) String releaseDate,
                         RedirectAttributes ra) {
        Product p = new Product();
        p.setId(id.intValue());
        p.setName(name);
        p.setCatId(categoryId.intValue());
        p.setPrice(price);
        String resolvedUrl = resolvePhotoUrl(photoFile, photoUrl);
        if (resolvedUrl != null) {
            p.setPhotoUrl(resolvedUrl);
        } else {
            // 保持原有图片不变
            Product existing = dessertService.getById(id);
            p.setPhotoUrl(existing != null ? existing.getPhotoUrl() : null);
        }
        p.setDescp(descp);
        if (releaseDate != null && !releaseDate.isEmpty())
            p.setReleaseDate(LocalDate.parse(releaseDate));
        dessertService.update(p);
        ra.addFlashAttribute("message", "✨ 商品更新成功！");
        return "redirect:/dessert/list";
    }

    @GetMapping("/delete/{id}")
    public String delete(@PathVariable Long id, RedirectAttributes ra) {
        dessertService.delete(id);
        ra.addFlashAttribute("message", "🗑️ 商品已删除");
        return "redirect:/dessert/list";
    }
}
