package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Reply_open_back_A_claude_g1 {
    private val pkg = "com.example.reply"
    private val timeout = 5_000L

    @Test
    fun openEmailAndGoBack() {
        val device: UiDevice = AppLauncher.launch(pkg)

        // Inbox is shown
        assertNotNull("Inbox search field not shown",
            device.wait(Until.findObject(By.pkg(pkg).text("Search emails")), timeout))

        // Open the email
        val item = device.wait(Until.findObject(By.pkg(pkg).text("High school reunion?")), timeout)
        assertNotNull("Email 'High school reunion?' not found in inbox", item)
        item.click()

        // Thread view: Back button and title
        assertNotNull("Thread view did not open",
            device.wait(Until.findObject(By.pkg(pkg).desc("Back")), timeout))
        assertTrue("Inbox search still visible in thread view",
            device.wait(Until.gone(By.pkg(pkg).text("Search emails")), timeout))
        val titles = device.findObjects(By.pkg(pkg).text("High school reunion?"))
        assertEquals("expected exactly one thread title", 1, titles.size)
        assertEquals("High school reunion?", titles[0].text)
        assertNotNull(device.findObject(By.pkg(pkg).text("7 Messages")))

        // Go back
        device.findObject(By.pkg(pkg).desc("Back")).click()

        assertNotNull("Inbox search field 'Search emails' not shown after back",
            device.wait(Until.findObject(By.pkg(pkg).text("Search emails")), timeout))
        assertTrue("Thread view still shown",
            device.wait(Until.gone(By.pkg(pkg).desc("Back")), timeout))
        assertTrue("Thread messages still shown",
            device.wait(Until.gone(By.pkg(pkg).text("7 Messages")), timeout))
    }
}
