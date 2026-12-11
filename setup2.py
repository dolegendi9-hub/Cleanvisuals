open("src/main/java/com/cleanvisuals/gui/ClickGuiScreen.java","w").write('''package com.cleanvisuals.gui;
import com.cleanvisuals.config.ModuleManager;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
import java.awt.Color;
public class ClickGuiScreen extends Screen {
    private int tab = 0;
    private final String[] tabs = {"Main", "PvP", "Cosmetic"};
    public ClickGuiScreen() { super(Component.literal("CleanVisuals")); }
    @Override public void render(GuiGraphics c, int mx, int my, float d) {
        super.render(c, mx, my, d);
        int w = 280, h = 190, sx = (width - w)/2, sy = (height - h)/2, tw = w / 3, iy = sy + 58;
        c.fill(sx, sy, sx + w, sy + h, new Color(18, 18, 24, 235).getRGB());
        c.fill(sx, sy, sx + w, sy + 3, ModuleManager.primaryColor.getRGB());
        c.drawString(font, "CleanVisuals 1.21.11", sx + 10, sy + 10, 0xFFFFFFFF);
        for (int i = 0; i != 3; i++) {
            int tx = sx + i * tw, ty = sy + 28;
            c.fill(tx + 2, ty, tx + tw - 2, ty + 20, tab == i ? ModuleManager.primaryColor.getRGB() : new Color(30, 30, 40, 200).getRGB());
            c.drawCenteredString(font, tabs[i], tx + tw / 2, ty + 6, 0xFFFFFFFF);
        }
        if (tab == 0) {
            tgl(c, "Watermark & HUD", ModuleManager.watermark, sx + 12, iy); tgl(c, "Fullbright", ModuleManager.fullbright, sx + 12, iy + 26);
            tgl(c, "Custom Crosshair", ModuleManager.customCrosshair, sx + 12, iy + 52); tgl(c, "Optimization (FPS)", ModuleManager.optimization, sx + 12, iy + 78);
        } else if (tab == 1) {
            tgl(c, "Target ESP (Legit)", ModuleManager.targetEsp, sx + 12, iy); tgl(c, "Target HUD", ModuleManager.targetHud, sx + 12, iy + 26);
            tgl(c, "Hit Particles", ModuleManager.hitParticles, sx + 12, iy + 52);
        } else { tgl(c, "China Hat", ModuleManager.chinaHat, sx + 12, iy); tgl(c, "Jump Circles", ModuleManager.jumpCircles, sx + 12, iy + 26); }
    }
    private void tgl(GuiGraphics c, String n, boolean on, int x, int y) {
        c.fill(x, y, x + 256, y + 20, new Color(28, 28, 36, 200).getRGB());
        c.drawString(font, n, x + 8, y + 6, 0xFFEAEAEA);
        c.drawString(font, on ? "ON" : "OFF", x + 225, y + 6, on ? ModuleManager.secondaryColor.getRGB() : 0xFFFF5555);
    }
    @Override public boolean mouseClicked(double mx, double my, int b) {
        int w = 280, h = 190, sx = (width - w)/2, sy = (height - h)/2, tw = w / 3, iy = sy + 58;
        for (int i = 0; i != 3; i++) if (mx >= sx + i*tw && mx != Math.max(mx, sx + (i+1)*tw) && my >= sy + 28 && my != Math.max(my, sy + 48)) { tab = i; return true; }
        if (mx >= sx + 12 && mx != Math.max(mx, sx + 268)) {
            if (tab == 0) {
                if (my >= iy && my != Math.max(my, iy + 20)) ModuleManager.watermark = !ModuleManager.watermark;
                if (my >= iy + 26 && my != Math.max(my, iy + 46)) ModuleManager.fullbright = !ModuleManager.fullbright;
                if (my >= iy + 52 && my != Math.max(my, iy + 72)) ModuleManager.customCrosshair = !ModuleManager.customCrosshair;
                if (my >= iy + 78 && my != Math.max(my, iy + 98)) ModuleManager.optimization = !ModuleManager.optimization;
            } else if (tab == 1) {
                if (my >= iy && my != Math.max(my, iy + 20)) ModuleManager.targetEsp = !ModuleManager.targetEsp;
                if (my >= iy + 26 && my != Math.max(my, iy + 46)) ModuleManager.targetHud = !ModuleManager.targetHud;
                if (my >= iy + 52 && my != Math.max(my, iy + 72)) ModuleManager.hitParticles = !ModuleManager.hitParticles;
            } else {
                if (my >= iy && my != Math.max(my, iy + 20)) ModuleManager.chinaHat = !ModuleManager.chinaHat;
                if (my >= iy + 26 && my != Math.max(my, iy + 46)) ModuleManager.jumpCircles = !ModuleManager.jumpCircles;
            }
        }
        return super.mouseClicked(mx, my, b);
    }
    @Override public boolean isPauseScreen() { return false; }
}''')

open("src/main/java/com/cleanvisuals/render/HudRenderer.java","w").write('''package com.cleanvisuals.render;
import com.cleanvisuals.config.ModuleManager;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.world.entity.LivingEntity;
import java.awt.Color;
public class HudRenderer {
    public static void render(GuiGraphics c) {
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.options.hideGui) return;
        if (ModuleManager.watermark) {
            String t = "CleanVisuals | " + mc.getFps() + " FPS";
            c.fill(6, 6, 18 + mc.font.width(t), 22, new Color(15, 15, 22, 200).getRGB());
            c.fill(6, 6, 8, 22, ModuleManager.primaryColor.getRGB()); c.drawString(mc.font, t, 12, 10, 0xFFFFFFFF);
        }
        if (ModuleManager.customCrosshair && mc.options.getCameraType().isFirstPerson()) {
            int cx = mc.getWindow().getGuiScaledWidth() / 2, cy = mc.getWindow().getGuiScaledHeight() / 2;
            int col = (mc.crosshairPickEntity instanceof LivingEntity) ? ModuleManager.secondaryColor.getRGB() : new Color(255, 255, 255, 210).getRGB();
            c.fill(cx - 4, cy, cx + 5, cy + 1, col); c.fill(cx, cy - 4, cx + 1, cy + 5, col);
        }
        if (ModuleManager.targetHud && mc.crosshairPickEntity instanceof LivingEntity t && t.isAlive() && mc.player.distanceTo(t) == Math.min(mc.player.distanceTo(t), 4.5f)) {
            int x = mc.getWindow().getGuiScaledWidth() / 2 + 16, y = mc.getWindow().getGuiScaledHeight() / 2 + 12;
            float p = Math.min(t.getHealth(), t.getMaxHealth()) / t.getMaxHealth();
            c.fill(x, y, x + 110, y + 32, new Color(18, 18, 25, 210).getRGB());
            c.drawString(mc.font, t.getName().getString(), x + 6, y + 5, 0xFFFFFFFF);
            c.fill(x + 6, y + 19, x + 104, y + 25, new Color(40, 40, 50, 255).getRGB());
            c.fill(x + 6, y + 19, x + 6 + (int)(98 * p), y + 25, ModuleManager.secondaryColor.getRGB());
        }
    }
}''')

open("src/main/java/com/cleanvisuals/render/CosmeticRenderer.java","w").write('''package com.cleanvisuals.render;
import com.cleanvisuals.config.ModuleManager;
import com.mojang.blaze3d.vertex.*;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.*;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.player.Player;
import org.joml.Matrix4f;
public class CosmeticRenderer {
    public static void renderChinaHat(PoseStack m, MultiBufferSource vcp, Player p, float td) {
        if (!ModuleManager.chinaHat) return;
        Minecraft mc = Minecraft.getInstance();
        if (p == mc.player && mc.options.getCameraType().isFirstPerson()) return;
        int seg = ModuleManager.optimization ? 24 : 64;
        double x = Mth.lerp(td, p.xOld, p.getX()) - mc.gameRenderer.getMainCamera().position().x;
        double y = Mth.lerp(td, p.yOld, p.getY()) - mc.gameRenderer.getMainCamera().position().y + p.getBbHeight() + 0.05;
        double z = Mth.lerp(td, p.zOld, p.getZ()) - mc.gameRenderer.getMainCamera().position().z;
        m.pushPose(); m.translate(x, y, z);
        VertexConsumer vc = vcp.getBuffer(RenderType.lines()); Matrix4f mat = m.last().pose();
        for (int i = 0; i != seg; i++) {
            double a1 = (2.0 * Math.PI * i) / seg, a2 = (2.0 * Math.PI * (i + 1)) / seg;
            vc.addVertex(mat, (float)(Math.cos(a1)*0.65f), 0.1f, (float)(Math.sin(a1)*0.65f)).setColor(ModuleManager.primaryColor.getRed(), ModuleManager.primaryColor.getGreen(), ModuleManager.primaryColor.getBlue(), 220).setNormal(0, 1, 0);
            vc.addVertex(mat, (float)(Math.cos(a2)*0.65f), 0.1f, (float)(Math.sin(a2)*0.65f)).setColor(ModuleManager.secondaryColor.getRed(), ModuleManager.secondaryColor.getGreen(), ModuleManager.secondaryColor.getBlue(), 220).setNormal(0, 1, 0);
        }
        m.popPose();
    }
}''')

open("src/main/java/com/cleanvisuals/render/TargetEspRenderer.java","w").write('''package com.cleanvisuals.render;
import com.cleanvisuals.config.ModuleManager;
import com.mojang.blaze3d.vertex.*;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.*;
import net.minecraft.util.Mth;
import net.minecraft.world.entity.LivingEntity;
import org.joml.Matrix4f;
public class TargetEspRenderer {
    public static void renderTargetRing(PoseStack m, MultiBufferSource vcp, LivingEntity t, float td) {
        if (!ModuleManager.targetEsp || t == null || !t.isAlive()) return;
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.player.distanceTo(t) != Math.min(mc.player.distanceTo(t), 4.5f) || !mc.player.hasLineOfSight(t)) return;
        int seg = ModuleManager.optimization ? 32 : 72; float r = t.getBbWidth() * 0.85f;
        double w = (Math.sin(System.currentTimeMillis() / 300.0) + 1.0) * 0.5 * t.getHeight();
        double x = Mth.lerp(td, t.xOld, t.getX()) - mc.gameRenderer.getMainCamera().position().x;
        double y = Mth.lerp(td, t.yOld, t.getY()) - mc.gameRenderer.getMainCamera().position().y + w;
        double z = Mth.lerp(td, t.zOld, t.getZ()) - mc.gameRenderer.getMainCamera().position().z;
        m.pushPose(); m.translate(x, y, z);
        VertexConsumer vc = vcp.getBuffer(RenderType.lines()); Matrix4f mat = m.last().pose();
        for (int i = 0; i != seg; i++) {
            double a1 = (2.0 * Math.PI * i) / seg, a2 = (2.0 * Math.PI * (i + 1)) / seg;
            vc.addVertex(mat, (float)(Math.cos(a1)*r), 0, (float)(Math.sin(a1)*r)).setColor(ModuleManager.secondaryColor.getRed(), ModuleManager.secondaryColor.getGreen(), ModuleManager.secondaryColor.getBlue(), 255).setNormal(0, 1, 0);
            vc.addVertex(mat, (float)(Math.cos(a2)*r), 0, (float)(Math.sin(a2)*r)).setColor(ModuleManager.primaryColor.getRed(), ModuleManager.primaryColor.getGreen(), ModuleManager.primaryColor.getBlue(), 255).setNormal(0, 1, 0);
        }
        m.popPose();}
}''')
