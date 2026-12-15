package org.uitestgen.harness

import androidx.test.uiautomator.By
import androidx.test.uiautomator.BySelector
import org.json.JSONObject

/** Builds a BySelector from a Test IR locator (same contract as src/uitestgen/locator.py). */
object LocatorJson {
    fun toSelector(json: JSONObject, pkg: String? = null): BySelector {
        var selector: BySelector? = null
        fun add(next: (BySelector?) -> BySelector) { selector = next(selector) }
        if (pkg != null) add { it?.pkg(pkg) ?: By.pkg(pkg) }
        if (json.has("resource_id")) json.getString("resource_id").let { v -> add { it?.res(v) ?: By.res(v) } }
        if (json.has("text")) json.getString("text").let { v -> add { it?.text(v) ?: By.text(v) } }
        if (json.has("content_desc")) json.getString("content_desc").let { v -> add { it?.desc(v) ?: By.desc(v) } }
        if (json.has("class_name")) json.getString("class_name").let { v -> add { it?.clazz(v) ?: By.clazz(v) } }
        if (json.has("text_contains")) json.getString("text_contains").let { v -> add { it?.textContains(v) ?: By.textContains(v) } }
        if (json.has("content_desc_contains")) json.getString("content_desc_contains").let { v -> add { it?.descContains(v) ?: By.descContains(v) } }
        if (json.has("clickable")) json.getBoolean("clickable").let { v -> add { it?.clickable(v) ?: By.clickable(v) } }
        val descendants = mutableListOf<JSONObject>()
        if (json.has("has_descendant")) descendants.add(json.getJSONObject("has_descendant"))
        if (json.has("has_descendants")) {
            val items = json.getJSONArray("has_descendants")
            for (i in 0 until items.length()) descendants.add(items.getJSONObject(i))
        }
        for (d in descendants) {
            val inner = toSelector(d)
            add { it?.hasDescendant(inner) ?: By.hasDescendant(inner) }
        }
        if (json.has("has_parent")) {
            val parent = toSelector(json.getJSONObject("has_parent"))
            add { it?.hasParent(parent) ?: By.hasParent(parent) }
        }
        return selector ?: error("empty locator: $json")
    }
}
