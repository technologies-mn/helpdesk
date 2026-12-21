SELECT * FROM devices WHERE status = 'Repair';
SELECT * FROM devices WHERE status = 'Spare';
SELECT device_type, COUNT(*) AS total FROM devices GROUP BY device_type;