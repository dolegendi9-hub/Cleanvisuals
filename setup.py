import os, zipfile

with zipfile.ZipFile("mod visuals AI.zip") as z:
    for f in z.namelist():
        if "/src/" not in f and not f.startswith("src/"):
            p = f.split("mod visuals AI/")[-1]
            if p and not p.endswith("/"):
                os.makedirs(os.path.dirname(p) or ".", exist_ok=True)
                open(p, "wb").write(z.read(f))

os.system("rm -rf src")
for d in ["src/main/resources", "src/client/java/com/cleanvisuals/config", "src/client/java/com/cleanvisuals/gui", "src/client/java/com/cleanvisuals/render"]:
    os.makedirs(d, exist_ok=True)

open("src/main/resources/fabric.mod.json","w").write('{"schemaVersion":1,"id":"cleanvisuals","version":"1.0.0","name":"CleanVisuals","environment":"client","entrypoints":{"client":["com.cleanvisuals.CleanVisualsMod"]},"depends":{"fabricloader":">=0.16.9","minecraft":"1.21.11","java":">=21","fabric-api":"*"}}')

open("src/client/java/com/cleanvisuals/config/ModuleManager.java","w").write('''package com.cleanvisuals.config;
import java.awt.Color;
public class ModuleManager {
    public static boolean watermark = true, fullbright = true, customCrosshair = true, optimization = true;
    public static boolean targetEsp = true, targetHud = true, hitParticles = true;
    public static boolean chinaHat = true, jumpCircles = true;
    public static Color primaryColor = new Color(138, 43, 226, 220), secondaryColor = new Color(0, 210, 255, 220);
}''')

open("src/client/java/com/cleanvisuals/CleanVisualsMod.java","w").write('''package com.cleanvisuals;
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
