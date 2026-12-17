package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import java.util.regex.Pattern
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_info_A_claude_g1 {
    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L
    private val dialogText = "Functionality not available 🙈"

    @Test
    fun openChannelInfoAndCloseDialog() {
        val device = AppLauncher.launch(pkg)

        // We are in the 'composers' chat
        assertNotNull("composers chat not shown", device.wait(Until.findObject(By.text("composers")), timeout))

        val info = device.wait(Until.findObject(By.desc("Information")), timeout)
        assertNotNull("Information button not found", info)
        info.click()

        val dialog = device.wait(Until.findObject(By.text(dialogText)), timeout)
        assertNotNull("Dialog with '$dialogText' not shown", dialog)

        val close = device.wait(Until.findObject(By.text(Pattern.compile("(?i)close"))), timeout)
        assertNotNull("Close button not found", close)
        close.click()

        assertTrue("Dialog still shown after closing", device.wait(Until.gone(By.text(dialogText)), timeout))
        assertNotNull("composers chat not visible after closing",
            device.wait(Until.findObject(By.text("composers")), timeout))
        assertNotNull("Information button not visible after closing",
            device.wait(Until.findObject(By.desc("Information")), timeout))
    }
}
