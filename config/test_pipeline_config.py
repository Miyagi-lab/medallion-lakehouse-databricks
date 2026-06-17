"""
Unit tests for pipeline_config.py

Tests validate:
- Path configurations are properly formatted
- Table names follow naming conventions
- Pipeline settings have required keys
- URLs are valid
- All configuration constants are defined
"""

import unittest
import sys
import os

# Add the config directory to the path to import pipeline_config
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pipeline_config as config


class TestPipelineConfig(unittest.TestCase):
    """Test suite for pipeline configuration"""

    def test_base_path_defined(self):
        """Test that BASE_PATH is defined and not empty"""
        self.assertTrue(hasattr(config, 'BASE_PATH'))
        self.assertIsNotNone(config.BASE_PATH)
        self.assertIsInstance(config.BASE_PATH, str)
        self.assertGreater(len(config.BASE_PATH), 0)

    def test_base_path_format(self):
        """Test that BASE_PATH follows DBFS format"""
        self.assertTrue(
            config.BASE_PATH.startswith('dbfs:/') or config.BASE_PATH.startswith('/'),
            "BASE_PATH should start with 'dbfs:/' or '/'"
        )

    def test_layer_paths_defined(self):
        """Test that all medallion layer paths are defined"""
        required_paths = ['BRONZE_PATH', 'SILVER_PATH', 'GOLD_PATH']
        for path_name in required_paths:
            with self.subTest(path=path_name):
                self.assertTrue(hasattr(config, path_name), f"{path_name} is not defined")
                path_value = getattr(config, path_name)
                self.assertIsInstance(path_value, str)
                self.assertGreater(len(path_value), 0)

    def test_layer_paths_contain_base_path(self):
        """Test that layer paths include the base path"""
        self.assertIn(config.BASE_PATH, config.BRONZE_PATH)
        self.assertIn(config.BASE_PATH, config.SILVER_PATH)
        self.assertIn(config.BASE_PATH, config.GOLD_PATH)

    def test_layer_paths_are_unique(self):
        """Test that each layer path is unique"""
        paths = [config.BRONZE_PATH, config.SILVER_PATH, config.GOLD_PATH]
        self.assertEqual(len(paths), len(set(paths)), "Layer paths should be unique")

    def test_layer_paths_follow_naming_convention(self):
        """Test that layer paths include their respective layer names"""
        self.assertIn('bronze', config.BRONZE_PATH.lower())
        self.assertIn('silver', config.SILVER_PATH.lower())
        self.assertIn('gold', config.GOLD_PATH.lower())

    def test_source_url_defined(self):
        """Test that source URL components are defined"""
        self.assertTrue(hasattr(config, 'SOURCE_BASE_URL'))
        self.assertTrue(hasattr(config, 'SOURCE_FILE'))
        self.assertTrue(hasattr(config, 'SOURCE_PATH'))

    def test_source_url_format(self):
        """Test that SOURCE_BASE_URL is a valid HTTPS URL"""
        self.assertTrue(
            config.SOURCE_BASE_URL.startswith('https://'),
            "SOURCE_BASE_URL should start with 'https://'"
        )

    def test_source_path_combines_url_and_file(self):
        """Test that SOURCE_PATH properly combines base URL and filename"""
        expected = f"{config.SOURCE_BASE_URL}/{config.SOURCE_FILE}"
        self.assertEqual(config.SOURCE_PATH, expected)

    def test_source_file_is_parquet(self):
        """Test that source file has .parquet extension"""
        self.assertTrue(
            config.SOURCE_FILE.endswith('.parquet'),
            "SOURCE_FILE should have .parquet extension"
        )

    def test_table_names_defined(self):
        """Test that Delta table names are defined"""
        self.assertTrue(hasattr(config, 'SILVER_TABLE'))
        self.assertTrue(hasattr(config, 'GOLD_TABLE'))
        self.assertIsInstance(config.SILVER_TABLE, str)
        self.assertIsInstance(config.GOLD_TABLE, str)

    def test_table_names_format(self):
        """Test that table names follow catalog.schema.table or schema.table format"""
        # Check for schema.table format (at least one dot)
        self.assertIn('.', config.SILVER_TABLE, "SILVER_TABLE should be in schema.table format")
        self.assertIn('.', config.GOLD_TABLE, "GOLD_TABLE should be in schema.table format")

    def test_table_names_are_unique(self):
        """Test that table names are unique"""
        self.assertNotEqual(config.SILVER_TABLE, config.GOLD_TABLE)

    def test_pipeline_settings_defined(self):
        """Test that PIPELINE settings dictionary is defined"""
        self.assertTrue(hasattr(config, 'PIPELINE'))
        self.assertIsInstance(config.PIPELINE, dict)

    def test_pipeline_has_required_keys(self):
        """Test that PIPELINE dictionary has required configuration keys"""
        required_keys = ['source_year', 'source_month', 'write_mode']
        for key in required_keys:
            with self.subTest(key=key):
                self.assertIn(key, config.PIPELINE, f"PIPELINE missing required key: {key}")

    def test_pipeline_source_year_format(self):
        """Test that source_year is a valid 4-digit year string"""
        year = config.PIPELINE['source_year']
        self.assertIsInstance(year, str)
        self.assertEqual(len(year), 4, "source_year should be 4 digits")
        self.assertTrue(year.isdigit(), "source_year should contain only digits")
        year_int = int(year)
        self.assertGreaterEqual(year_int, 2000, "source_year should be >= 2000")
        self.assertLessEqual(year_int, 2100, "source_year should be <= 2100")

    def test_pipeline_source_month_format(self):
        """Test that source_month is a valid 2-digit month string"""
        month = config.PIPELINE['source_month']
        self.assertIsInstance(month, str)
        self.assertEqual(len(month), 2, "source_month should be 2 digits")
        self.assertTrue(month.isdigit(), "source_month should contain only digits")
        month_int = int(month)
        self.assertGreaterEqual(month_int, 1, "source_month should be >= 1")
        self.assertLessEqual(month_int, 12, "source_month should be <= 12")

    def test_pipeline_write_mode_valid(self):
        """Test that write_mode is a valid Spark write mode"""
        valid_modes = ['overwrite', 'append', 'ignore', 'error', 'errorifexists']
        write_mode = config.PIPELINE['write_mode']
        self.assertIn(
            write_mode.lower(),
            valid_modes,
            f"write_mode should be one of {valid_modes}"
        )

    def test_source_file_matches_pipeline_date(self):
        """Test that SOURCE_FILE date matches PIPELINE year and month"""
        year = config.PIPELINE['source_year']
        month = config.PIPELINE['source_month']
        expected_date_pattern = f"{year}-{month}"
        self.assertIn(
            expected_date_pattern,
            config.SOURCE_FILE,
            f"SOURCE_FILE should contain date pattern {expected_date_pattern}"
        )


class TestConfigurationIntegrity(unittest.TestCase):
    """Test suite for overall configuration integrity"""

    def test_no_hardcoded_paths_with_spaces(self):
        """Test that paths don't contain spaces (which can cause issues)"""
        paths = [
            config.BASE_PATH,
            config.BRONZE_PATH,
            config.SILVER_PATH,
            config.GOLD_PATH
        ]
        for path in paths:
            self.assertNotIn(' ', path, f"Path should not contain spaces: {path}")

    def test_configuration_is_consistent(self):
        """Test that related configurations are consistent"""
        # Verify that layer paths all use the same base
        base = config.BASE_PATH
        self.assertTrue(config.BRONZE_PATH.startswith(base))
        self.assertTrue(config.SILVER_PATH.startswith(base))
        self.assertTrue(config.GOLD_PATH.startswith(base))

    def test_all_required_constants_exist(self):
        """Test that all expected configuration constants are defined"""
        required_constants = [
            'BASE_PATH',
            'BRONZE_PATH',
            'SILVER_PATH',
            'GOLD_PATH',
            'SOURCE_BASE_URL',
            'SOURCE_FILE',
            'SOURCE_PATH',
            'SILVER_TABLE',
            'GOLD_TABLE',
            'PIPELINE'
        ]
        for constant in required_constants:
            with self.subTest(constant=constant):
                self.assertTrue(
                    hasattr(config, constant),
                    f"Required constant {constant} is not defined"
                )


if __name__ == '__main__':
    # Run tests with verbose output
    unittest.main(verbosity=2)
