import os, zipfile

with zipfile.ZipFile("mod visuals AI.zip") as z:
    for f in z.namelist():
        if not "/src/" in f and not f.startswith("src/"):
            p = f.replace("mod visuals AI/", "", 1)
            if p and not p.endswith("/"):
                os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
                open(p, "wb").write(z.read(f))

os.system("rm -rf src")
for d in ["src/main/resources", "src/main/java/com/cleanvisuals/config", "src/main/java/com/cleanvisuals/gui", "src/main/java/com/cleanvisuals/render"]:
    os.makedirs(d, exist_ok=True)

open("src/main/resources/fabric.mod.json","w").write('{"schemaVersion":1,"id":"cleanvisuals","version":"1.0.0","name":"CleanVisuals","environment":"client","entrypoints":{"client":["com.cleanvisuals.CleanVisualsMod"]},"depends":{"fabricloader":">=0.16.9","minecraft":"1.21.11","java":">=21","fabric-api":"*"}}')

open("src/main/java/com/cleanvisuals/config/ModuleManager.java","w").write('''package com.cleanvisuals.config;
import java.awt.Color;
public class ModuleManager {
    public static boolean watermark = true, fullbright = true, customCrosshair = true, optimization = true;
    public static boolean targetEsp = true, targetHud = true, hitParticles = true;
    public static boolean chinaHat = true, jumpCircles = true;
    public static Color primaryColor = new Color(138, 43, 226, 220), secondaryColor = new Color(0, 210, 255, 220);
}''')

open("src/main/java/com/cleanvisuals/CleanVisualsMod.java","w").write('''package com.cleanvisuals;
import com.cleanvisuals.config.ModuleManager;
import com.cleanvisuals.gui.ClickGuiScreen;
import com.cleanvisuals.render.*;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.world.WorldRenderEvents;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.Identifier;
import net.minecraft.world.entity.LivingEntity;
import net.minecraft.world.entity.player.Player;
import org.lwjgl.glfw.GLFW;
public class CleanVisualsMod implements ClientModInitializer {
    public static KeyMapping openGuiKey;
    @Override public void onInitializeClient() {
        openGuiKey = KeyMappingHelper.registerKeyBinding(new KeyMapping("key.cleanvisuals.gui", InputConstants.Type.KEYSYM, GLFW.GLFW_KEY_RIGHT_SHIFT, KeyMapping.Category.MISC));
        ClientTickEvents.END_CLIENT_TICK.register(c -> {
            while (openGuiKey.consumeClick()) if (c.screen == null) c.setScreen(new ClickGuiScreen());
            if (c.options != null) c.options.gamma().set(ModuleManager.fullbright ? 15.0 : Math.min(c.options.gamma().get(), 1.0));
        });
        HudElementRegistry.addLast(Identifier.fromNamespaceAndPath("cleanvisuals", "hud"), (g, d) -> HudRenderer.render(g));
        WorldRenderEvents.AFTER_ENTITIES.register(ctx -> {
            if (ctx.world() == null || ctx.matrices() == null || ctx.consumers() == null) return;
            float pt = Minecraft.getInstance().getDeltaTracker().getGameTimeDeltaPartialTick(true);
            for (Player p : ctx.world().players()) CosmeticRenderer.renderChinaHat(ctx.matrices(), ctx.consumers(), p, pt);
            if (Minecraft.getInstance().crosshairPickEntity instanceof LivingEntity t) TargetEspRenderer.renderTargetRing(ctx.matrices(), ctx.consumers(), t, pt);
        });
    }
}''')

open("src/main/java/com/cleanvisuals/gui/ClickGuiScreen.java","w").write('''package com.cleanvisuals.gui;
import com.cleanvisuals.config.ModuleManager;
import net.minecraft.client.gui.GuiGraphics;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.input.MouseButtonEvent;
import net.minecraft.network.chat.Component;
import java.awt.Color;
public class ClickGuiScreen extends Screen {
    private int tab = 0;
    private final String[] tabs = {"Main", "PvP", "Cosmetic"};
    public ClickGuiScreen() { super(Component.literal("CleanVisuals")); }
    @Override public void render(GuiGraphics c, int mx, int my, float d) {
        super.render(c, mx, my, d);
        int w = 280, h = 190, sx = (width - w)/2, sy = (height - h)/2, tw = w / 3;
        c.fill(sx, sy, sx + w, sy + h, new Color(18, 18, 24, 235).getRGB());
        c.fill(sx, sy, sx + w, sy + 3, ModuleManager.primaryColor.getRGB());
        c.drawString(font, "CleanVisuals 1.21.11", sx + 10, sy + 10, 0xFFFFFFFF);
        for (int i = 0; i != 3; i++) {
            int tx = sx + i * tw, ty = sy + 28;
            c.fill(tx + 2, ty, tx + tw - 2, ty + 20, tab == i ? ModuleManager.primaryColor.getRGB() : new Color(30, 30, 40, 200).getRGB());
            c.drawCenteredString(font, tabs[i], tx + tw / 2, ty + 6, 0xFFFFFFFF);
        }
        int iy = sy + 58;
        if (tab == 0) {
            tgl(c, "Watermark & HUD", ModuleManager.watermark, sx + 12, iy);
            tgl(c, "Fullbright", ModuleManager.fullbright, sx + 12, iy + 26);
            tgl(c, "Custom Crosshair", ModuleManager.customCrosshair, sx + 12, iy + 52);
            tgl(c, "Optimization (FPS)", ModuleManager.optimization, sx + 12, iy + 78);
        } else if (tab == 1) {
            tgl(c, "Target ESP (Legit)", ModuleManager.targetEsp, sx + 12, iy);
            tgl(c, "Target HUD", ModuleManager.targetHud, sx + 12, iy + 26);
            tgl(c, "Hit Particles", ModuleManager.hitParticles, sx + 12, iy + 52);
        } else {
            tgl(c, "China Hat", ModuleManager.chinaHat, sx + 12, iy);
            tgl(c, "Jump Circles", ModuleManager.jumpCircles, sx + 12, iy + 26);
        }
    }
    private void tgl(GuiGraphics c, String n, boolean on, int x, int y) {
        c.fill(x, y, x + 256, y + 20, new Color(28, 28, 36, 200).getRGB());
        c.drawString(font, n, x + 8, y + 6, 0xFFEAEAEA);
        c.drawString(font, on ? "ON" : "OFF", x + 225, y + 6, on ? ModuleManager.secondaryColor.getRGB() : 0xFFFF5555);
    }
    @Override public boolean mouseClicked(MouseButtonEvent e, boolean d) {
        double mx = e.x(), my = e.y();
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
        return super.mouseClicked(e, d);
    }
    @Override public boolean isPauseScreen() { return false; }
}''')
