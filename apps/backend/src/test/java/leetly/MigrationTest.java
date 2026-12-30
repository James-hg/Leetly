package leetly;

import java.nio.file.Path;
import org.flywaydb.core.Flyway;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.io.TempDir;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.jdbc.datasource.DriverManagerDataSource;

import static org.junit.jupiter.api.Assertions.*;

class MigrationTest {
    @Test
    void reopenPreservesEventsAndRejectsDuplicateIds(@TempDir Path dir) {
        String url = "jdbc:sqlite:" + dir.resolve("practice.sqlite");
        var source = new DriverManagerDataSource(url);
        var migrations = Flyway.configure().dataSource(source).load();
        assertEquals(1, migrations.migrate().migrationsExecuted);
        var db = new JdbcTemplate(source);
        String insert = "INSERT INTO practice_event VALUES (?, ?, ?, ?, ?)";
        Object[] event = {"sample", "session.started", 1, "2026-01-01T00:00:00Z", "{}"};
        db.update(insert, event);
        assertEquals(0, Flyway.configure().dataSource(new DriverManagerDataSource(url))
                .load().migrate().migrationsExecuted);
        assertThrows(org.springframework.dao.DataAccessException.class, () -> db.update(insert, event));
        assertEquals(1, db.queryForObject("SELECT count(*) FROM practice_event", Integer.class));
    }
}
