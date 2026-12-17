package org.uitestgen.harness

import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.uiautomator.By
import org.junit.Test
import org.junit.runner.RunWith
import org.uitestgen.harness.UiChecks.assertVisible
import org.uitestgen.harness.UiChecks.one

/** Hand-written check of the harness itself (checkpoint KT1); not part of the pilot. */
@RunWith(AndroidJUnit4::class)
class SmokeReplyTest {
    @Test
    fun openEmailShowsThreadAndBackReturnsToInbox() {
        val device = AppLauncher.launch("com.example.reply")
        one(device, By.clickable(true).hasDescendant(By.text("Brunch this weekend?"))).click()
        // Thread content is shuffled on every launch (LocalEmailsDataProvider: threads.shuffled()),
        // so only deterministic elements are checked: the header and the message count.
        assertVisible(device, By.text("7 Messages"))
        one(device, By.clickable(true).hasDescendant(By.desc("Back"))).click()
        assertVisible(device, By.text("Package shipped!"))
    }
}
