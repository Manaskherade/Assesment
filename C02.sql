
SELECT d.id,COUNT(r.id) AS reading_count, AVG(r.value) AS average_value, MAX(r.value) AS maximum_value
FROM devices AS d
LEFT JOIN readings AS r
    ON r.device_id = d.id 
    AND r.recorded_at >= 3 
    AND r.recorded_at < 4
WHERE d.id = 2 AND d.tenant_id = 1
GROUP BY d.id;
