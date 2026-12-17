package org.uitestgen.harness.generated

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.AppLauncher
import org.uitestgen.harness.UiChecks

@RunWith(AndroidJUnit4::class)
class Reply_open_back_A_agy_g1 {

    @Test
    fun openEmailAndGoBackToInbox() {
        val device = AppLauncher.launch("com.example.reply")

        // Verify inbox is shown and open the email 'High school reunion?'
        UiChecks.assertVisible(device, By.text("Search emails"))
        UiChecks.click(device, By.text("High school reunion?"))

        // Verify the opened email thread is shown with title 'High school reunion?'
        UiChecks.assertAbsent(device, By.text("Search emails"))
        UiChecks.assertVisible(device, By.desc("Back"))
        UiChecks.assertVisible(device, By.text("High school reunion?"))
        UiChecks.assertVisible(device, By.text("7 Messages"))

        // Go back to the inbox
        UiChecks.click(device, By.desc("Back"))

        // Verify inbox with search field 'Search emails' is shown and thread is no longer shown
        UiChecks.assertVisible(device, By.text("Search emails"))
        UiChecks.assertAbsent(device, By.desc("Back"))
        UiChecks.assertAbsent(device, By.text("7 Messages"))
        UiChecks.assertAbsent(device, By.text("Reply All"))
    }
}
