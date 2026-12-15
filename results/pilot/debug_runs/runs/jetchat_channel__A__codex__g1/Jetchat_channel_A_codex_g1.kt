package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Jetchat_channel_A_codex_g1 {
    @Test
    fun opensDroidconNycFromNavigationDrawer() {
        val packageName = "com.example.compose.jetchat"
        val channelName = "droidcon-nyc"
        val device = AppLauncher.launch(packageName)

        val chatHeader = By.pkg(packageName).clickable(true)
            .hasChild(By.desc("Open navigation drawer"))
        UiChecks.one(device, chatHeader).click()

        val channelRow = By.pkg(packageName).clickable(true)
            .hasChild(By.text(channelName))
        UiChecks.one(device, channelRow).click()

        UiChecks.assertVisible(device, By.text(channelName).hasParent(chatHeader))
    }
}
