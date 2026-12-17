package org.uitestgen.harness

import android.os.Bundle
import android.util.Base64
import androidx.test.ext.junit.runners.AndroidJUnit4
import androidx.test.platform.app.InstrumentationRegistry
import androidx.test.uiautomator.UiDevice
import org.junit.Test
import org.junit.runner.RunWith
import java.io.ByteArrayOutputStream

/**
 * Dumps the hierarchy of ALL interactive windows of the current screen with
 * UiDevice.dumpWindowHierarchy, without touching the app. `adb shell uiautomator dump`
 * writes only the active window, which made the snapshot-based validator miss elements of a
 * second window (NIRM 3, Reply search screen). The XML is returned base64-encoded in the
 * instrumentation status line "dump_xml".
 */
@RunWith(AndroidJUnit4::class)
class DumpTest {
    @Test
    fun dump() {
        val instrumentation = InstrumentationRegistry.getInstrumentation()
        val device = UiDevice.getInstance(instrumentation)
        device.waitForIdle()
        val out = ByteArrayOutputStream()
        device.dumpWindowHierarchy(out)
        val status = Bundle()
        status.putString("dump_xml", Base64.encodeToString(out.toByteArray(), Base64.NO_WRAP))
        instrumentation.sendStatus(2, status)
    }
}
