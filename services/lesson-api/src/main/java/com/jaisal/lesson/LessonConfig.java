package com.jaisal.lesson;

import com.fasterxml.jackson.databind.ObjectMapper;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

import java.nio.file.Path;

@Configuration
public class LessonConfig {

    @Bean
    ObjectMapper lessonObjectMapper() {
        return Ledger.lessonMapper();
    }

    @Bean
    Ledger ledger(ObjectMapper lessonObjectMapper, @Value("${lesson.ledger}") String ledgerPath) {
        return new Ledger(Path.of(ledgerPath), lessonObjectMapper);
    }

    @Bean
    LedgerService ledgerService(Ledger ledger, ObjectMapper lessonObjectMapper,
                                @Value("${lesson.corpus}") String corpusPath) {
        return new LedgerService(ledger, lessonObjectMapper, Path.of(corpusPath));
    }
}
