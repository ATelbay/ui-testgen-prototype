package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_channel_A_claude_g1 {
    private val pkg = "com.example.compose.jetchat"
    private val timeout = 5_000L

    @Test
    fun switchToDroidconNycChannel() {
        val device = AppLauncher.launch(pkg)

        // Initial channel header
        assertNotNull(device.wait(Until.findObject(By.pkg(pkg).text("composers")), timeout))

        // Open drawer
        val menu = device.wait(Until.findObject(By.pkg(pkg).desc("Open navigation drawer")), timeout)
        assertNotNull("drawer button not found", menu)
        menu.click()
        assertNotNull("drawer did not open",
            device.wait(Until.findObject(By.pkg(pkg).desc("Close navigation menu")), timeout))

        // Select channel
        val channel = device.wait(Until.findObject(By.pkg(pkg).text("droidcon-nyc")), timeout)
        assertNotNull("channel entry not found", channel)
        channel.click()

        // Drawer closes
        assertTrue("drawer did not close",
            device.wait(Until.gone(By.pkg(pkg).desc("Close navigation menu")), timeout))
        device.waitForIdle()

        // Header shows channel name
        assertNotNull("header does not show droidcon-nyc",
            device.wait(Until.findObject(By.pkg(pkg).text("droidcon-nyc")), timeout))
        assertTrue("old channel still shown in header",
            device.wait(Until.gone(By.pkg(pkg).text("composers")), timeout))
    }
}
