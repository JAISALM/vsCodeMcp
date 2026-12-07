package com.jaisal.lesson;

/** One ledger row (data/lesson/ledger.jsonl) — the author's table:
 *  date · type · verse_ref · surah · ayah_from · ayah_to · source · context ·
 *  title · file · status · notes. Defaults keep old rows + JSONL lenient. */
public class Episode {
    public String date;
    public String type;
    public String ref;
    public String surah = "";
    public int ayah_from = 0;
    public int ayah_to = 0;
    public String source = "";
    public String context = "";
    public String title = "";
    public String file = "";
    public String status = "produced";
    public String notes = "";
}
