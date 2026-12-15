package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.UiObject2
import androidx.test.uiautomator.Until
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import java.util.regex.Pattern

@RunWith(AndroidJUnit4::class)
class Reply_search_A_claude_g1 {

    private val pkg = "com.example.reply"
    private val timeout = 10_000L

    private fun waitFor(device: UiDevice, selector: androidx.test.uiautomator.BySelector, what: String): UiObject2 {
        val obj = device.wait(Until.findObject(selector), timeout)
        assertNotNull("Not found: $what", obj)
        return obj!!
    }

    @Test
    fun searchBonjourAndOpenEmail() {
        val device = AppLauncher.launch(pkg)

        // Open search bar
        waitFor(device, By.text("Search emails"), "search bar").click()
        waitFor(device, By.text("No search history"), "search view opened")
        device.waitForIdle()
        var typed = false
        for (attempt in 0 until 5) {
            try {
                val field = waitFor(device, By.clazz("android.widget.EditText").pkg(pkg), "search field")
                field.text = "Bonjour"
                if (device.wait(Until.hasObject(By.clazz("android.widget.EditText").text("Bonjour")), 2_000)) {
                    typed = true; break
                }
            } catch (e: androidx.test.uiautomator.StaleObjectException) {
                device.waitForIdle()
            }
        }
        assertTrue("Could not type 'Bonjour' into the search field", typed)

        // Expected: search results contain 'Bonjour from Paris' from Allison Trabucco
        val sender = waitFor(device, By.text("Allison Trabucco"), "result sender Allison Trabucco")
        val resultRow = sender.parent
        assertNotNull("Result row of Allison Trabucco", resultRow)
        val subject = resultRow.findObject(By.text("Bonjour from Paris"))
        assertNotNull("Search result 'Bonjour from Paris' from Allison Trabucco not found", subject)

        // Open the found email
        subject.click()

        // Expected: opened thread has title 'Bonjour from Paris'
        waitFor(device, By.text(Pattern.compile("\\d+ Messages?")), "thread header")
        assertTrue("Search field still visible; thread not opened",
            device.wait(Until.gone(By.clazz("android.widget.EditText").pkg(pkg)), timeout))
        val title = waitFor(device, By.text("Bonjour from Paris"), "thread title")
        assertEquals("Bonjour from Paris", title.text)
        val header = device.findObject(By.text(Pattern.compile("\\d+ Messages?")))
        assertTrue("Title should be the thread header above message count",
            title.visibleBounds.bottom <= header.visibleBounds.top + 5)
    }
}
