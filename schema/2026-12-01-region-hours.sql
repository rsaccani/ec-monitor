-- Flight hours per kind, attribution, country and admin-1 region (nightly.py, family hours_region). One row
-- per day, kind (free_flight, glider, powered, helicopter), attribution ('position': each segment where it began;
-- 'launch': the whole session in the region of its first flying fix), country (ISO code, '' at sea) and region
-- ('-' in a country without regions, '' at sea). Run once as root, before deploying the code that writes it:
--   mysql < schema/2026-12-01-region-hours.sql

USE ads_l;

CREATE TABLE IF NOT EXISTS `daily_region_hours` (
  `day` date NOT NULL,
  `kind` varchar(16) NOT NULL,
  `attribution` varchar(8) NOT NULL,
  `country` varchar(2) NOT NULL,
  `region` varchar(64) NOT NULL,
  `seconds` int(10) unsigned NOT NULL,
  PRIMARY KEY (`day`, `kind`, `attribution`, `country`, `region`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- The nightly replaces a day by DELETE then INSERT (write_family); the service user needs both.
GRANT SELECT, INSERT, DELETE ON ads_l.daily_region_hours TO 'ads_user'@'localhost';
