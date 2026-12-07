package com.jaisal.lesson;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import java.nio.file.Path;
import java.time.LocalDate;
import java.time.LocalDateTime;
import java.util.Arrays;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.TreeMap;

@RestController
public class EpisodeController {

    private final LedgerService svc;
    private final Ledger ledger;
    private final ObjectMapper om;
    private final Path csvOut;

    public EpisodeController(LedgerService svc, Ledger ledger, ObjectMapper om,
                             @Value("${lesson.csv-export}") String csvOut) {
        this.svc = svc;
        this.ledger = ledger;
        this.om = om;
        this.csvOut = Path.of(csvOut);
    }

    @GetMapping("/health")
    public Map<String, Object> health() {
        return Map.of("status", "ok", "service", "lesson-api",
                "truth", ledger.path().toString(), "time", LocalDateTime.now().toString());
    }

    /** THE DAILY GATE (D393): context the author picked -> TOP 5 -> he picks 1. */
    @GetMapping("/api/candidates")
    public Map<String, Object> candidates(
            @RequestParam("context") String context,
            @RequestParam(value = "n", defaultValue = "5") int n,
            @RequestParam(value = "date", required = false) String date) {
        LocalDate today = date != null ? LocalDate.parse(date) : LocalDate.now();
        List<String> tags = Arrays.stream(context.split(","))
                .map(String::trim).filter(s -> !s.isEmpty()).toList();
        List<LedgerService.Ranked> top = svc.top(n, tags, today);
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("date", today.toString());
        out.put("context", tags);
        out.put("count", top.size());
        out.put("candidates", top);
        return out;
    }

    @GetMapping("/api/episodes")
    public List<Episode> episodes(
            @RequestParam(value = "since", required = false) String since,
            @RequestParam(value = "type", required = false) String type,
            @RequestParam(value = "ref", required = false) String ref) {
        List<Episode> rows = ledger.read();
        rows.sort(Comparator.comparing(e -> e.date == null ? "" : e.date));
        return rows.stream()
                .filter(e -> since == null || (e.date != null && e.date.compareTo(since) >= 0))
                .filter(e -> type == null || type.equals(e.type))
                .filter(e -> ref == null || ref.equals(e.ref))
                .toList();
    }

    @PostMapping("/api/episodes")
    public ResponseEntity<Map<String, Object>> add(@RequestBody Episode ep) {
        if (ep.date == null || ep.date.isBlank()
                || ep.type == null || ep.type.isBlank()
                || ep.ref == null || ep.ref.isBlank()
                || ep.source == null || ep.source.isBlank()) {
            return ResponseEntity.badRequest().body(Map.of(
                    "error", "required: date, type, ref, source"));
        }
        ledger.append(ep);
        return ResponseEntity.status(201).body(Map.of("added", ep.ref, "date", ep.date));
    }

    @GetMapping("/api/episodes/export.csv")
    public ResponseEntity<byte[]> exportCsv() throws Exception {
        List<Episode> rows = ledger.read();
        svc.exportCsv(rows, csvOut);
        byte[] bytes = java.nio.file.Files.readAllBytes(csvOut);
        return ResponseEntity.ok()
                .header(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"ledger_export.csv\"")
                .contentType(MediaType.parseMediaType("text/csv"))
                .body(bytes);
    }

    @GetMapping("/api/stats")
    public Map<String, Object> stats() {
        List<Episode> rows = ledger.read();
        Map<String, Integer> byType = new TreeMap<>();
        rows.forEach(r -> byType.merge(r.type == null ? "?" : r.type, 1, Integer::sum));
        Map<String, Object> out = new LinkedHashMap<>();
        out.put("total", rows.size());
        out.put("by_type", byType);
        out.put("last", rows.size() > 5 ? rows.subList(rows.size() - 5, rows.size()) : rows);
        return out;
    }
}
