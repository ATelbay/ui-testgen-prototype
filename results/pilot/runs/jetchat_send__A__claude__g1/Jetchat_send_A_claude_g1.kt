package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import androidx.test.uiautomator.UiDevice
import androidx.test.uiautomator.Until
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertTrue
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher

@RunWith(AndroidJUnit4::class)
class Jetchat_send_A_claude_g1 {

    private val pkg = "com.example.compose.jetchat"
    private val timeout = 10_000L
    private val message = "Hello from the pilot"

    @Test
    fun sendMessageInComposers() {
        val device: UiDevice = AppLauncher.launch(pkg)

        // Expected 1: the 'composers' chat is open (title in the top app bar).
        val title = device.wait(Until.findObject(By.pkg(pkg).text("composers")), timeout)
        assertNotNull("Chat 'composers' is not open", title)
        val input = device.wait(Until.findObject(By.pkg(pkg).clazz("android.widget.EditText")), timeout)
        assertNotNull("Message field not found", input)

        // Type the message.
        input.click()
        input.text = message
        assertTrue(
            "Typed text not in message field",
            device.wait(Until.hasObject(By.pkg(pkg).clazz("android.widget.EditText").text(message)), timeout)
        )
        // Still in 'composers' right before sending.
        assertTrue("Chat 'composers' not open before sending",
            device.hasObject(By.pkg(pkg).text("composers")))

        // Send.
        val send = device.wait(Until.findObject(By.pkg(pkg).desc("Send")), timeout)
        assertNotNull("Send button not found", send)
        send.click()

        // Expected 2: message is shown in the conversation (and field is cleared).
        assertTrue(
            "Message field was not cleared after sending",
            device.wait(Until.gone(By.pkg(pkg).clazz("android.widget.EditText").text(message)), timeout)
        )
        val shown = device.wait(
            Until.findObject(By.pkg(pkg).clazz("android.widget.TextView").text(message)), timeout
        )
        assertNotNull("Sent message not shown in conversation", shown)
    }
}
