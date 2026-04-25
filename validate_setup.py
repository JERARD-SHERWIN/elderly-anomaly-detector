#!/usr/bin/env python
"""
Django + Power BI Integration - Setup Validation Script

This script verifies that all components are properly installed and configured.
Run this after setup to ensure everything works correctly.
"""

import os
import sys
import importlib
import json
from pathlib import Path

class SetupValidator:
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.checks_passed = 0
        self.checks_failed = 0
        self.warnings = []

    def print_header(self):
        print("\n" + "="*60)
        print("Django + Power BI Setup Validator")
        print("="*60 + "\n")

    def print_result(self, check_name, passed, message=""):
        if passed:
            print(f"✓ {check_name}")
            self.checks_passed += 1
        else:
            print(f"✗ {check_name}")
            if message:
                print(f"  → {message}")
            self.checks_failed += 1

    def check_python_version(self):
        """Check Python version is 3.9+"""
        required_version = (3, 9)
        current = sys.version_info[:2]
        passed = current >= required_version
        self.print_result(
            "Python Version Check",
            passed,
            f"Current: {'.'.join(map(str, current))}, Required: 3.9+"
        )

    def check_required_packages(self):
        """Check if required packages are installed"""
        required_packages = [
            'django',
            'pandas',
            'sklearn',
            'joblib',
            'requests',
            'msal',
        ]
        
        for package in required_packages:
            try:
                importlib.import_module(package)
                self.print_result(f"Package: {package.upper()}", True)
            except ImportError:
                self.print_result(
                    f"Package: {package.upper()}",
                    False,
                    f"Run: pip install {package}"
                )

    def check_project_structure(self):
        """Check if Django project structure exists"""
        required_dirs = [
            'routine_anomaly',
            'predictions',
            'templates',
            'static',
        ]
        
        for dir_name in required_dirs:
            dir_path = self.project_root / dir_name
            passed = dir_path.exists() and dir_path.is_dir()
            self.print_result(
                f"Directory: {dir_name}/",
                passed,
                f"Not found at {dir_path}" if not passed else ""
            )

    def check_key_files(self):
        """Check if key files exist"""
        required_files = [
            'manage.py',
            'requirements.txt',
            'routine_anomaly/settings.py',
            'routine_anomaly/urls.py',
            'predictions/views.py',
            'predictions/urls.py',
            'predictions/powerbi_utils.py',
            'templates/index.html',
            'static/style.css',
            'static/script.js',
            'anomaly_detection.py',
            'train_model.py',
        ]
        
        for file_name in required_files:
            file_path = self.project_root / file_name
            passed = file_path.exists() and file_path.is_file()
            self.print_result(
                f"File: {file_name}",
                passed,
                f"Not found at {file_path}" if not passed else ""
            )

    def check_model_exists(self):
        """Check if ML model is trained"""
        model_path = self.project_root / 'anomaly_model.pkl'
        passed = model_path.exists()
        if not passed:
            self.warnings.append(
                "ML Model not found: Run 'python train_model.py' to train the model"
            )
        self.print_result(
            "ML Model (anomaly_model.pkl)",
            passed,
            "Run: python train_model.py" if not passed else ""
        )

    def check_settings_validity(self):
        """Check if Django settings are valid"""
        try:
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'routine_anomaly.settings')
            import django
            django.setup()
            self.print_result("Django Settings Valid", True)
        except Exception as e:
            self.print_result(
                "Django Settings Valid",
                False,
                f"Error: {str(e)[:50]}"
            )

    def check_powerbi_config(self):
        """Check Power BI configuration"""
        try:
            from django.conf import settings
            config = settings.POWER_BI_CONFIG
            is_enabled = config.get('enabled', False)
            
            if is_enabled:
                required_keys = [
                    'client_id', 'client_secret', 'tenant_id',
                    'workspace_id', 'report_id'
                ]
                all_configured = all(
                    config.get(key) for key in required_keys
                )
                
                if all_configured:
                    self.print_result("Power BI Configuration", True)
                else:
                    missing = [k for k in required_keys if not config.get(k)]
                    self.print_result(
                        "Power BI Configuration",
                        False,
                        f"Missing: {', '.join(missing)}"
                    )
                    self.warnings.append(
                        f"Power BI not fully configured. Missing: {', '.join(missing)}"
                    )
            else:
                self.print_result("Power BI Configuration", True, "Disabled (ok)")
        except Exception as e:
            self.print_result(
                "Power BI Configuration",
                False,
                f"Error: {str(e)[:50]}"
            )

    def check_static_files(self):
        """Check key static files"""
        static_files = [
            'static/style.css',
            'static/script.js',
        ]
        for file_name in static_files:
            file_path = self.project_root / file_name
            passed = file_path.exists() and file_path.stat().st_size > 100
            self.print_result(
                f"Static File: {file_name}",
                passed
            )

    def check_templates(self):
        """Check key templates"""
        template_files = [
            'templates/index.html',
        ]
        for file_name in template_files:
            file_path = self.project_root / file_name
            passed = file_path.exists() and file_path.stat().st_size > 100
            self.print_result(
                f"Template: {file_name}",
                passed
            )

    def print_summary(self):
        """Print validation summary"""
        print("\n" + "="*60)
        print("VALIDATION SUMMARY")
        print("="*60)
        print(f"\n✓ Passed: {self.checks_passed}")
        print(f"✗ Failed: {self.checks_failed}")
        
        if self.warnings:
            print(f"\n⚠ Warnings ({len(self.warnings)}):")
            for warning in self.warnings:
                print(f"  • {warning}")
        
        print("\n" + "="*60)
        
        if self.checks_failed == 0:
            print("✓ All checks passed! You're ready to go!")
            print("\nNext steps:")
            print("  1. python train_model.py (if not done)")
            print("  2. python manage.py runserver")
            print("  3. Visit: http://localhost:8000")
        else:
            print("✗ Some checks failed. Please fix the issues above.")
        
        print("="*60 + "\n")

    def run_all_checks(self):
        """Run all validation checks"""
        self.print_header()
        
        print("▶ Checking Python and Packages...\n")
        self.check_python_version()
        self.check_required_packages()
        
        print("\n▶ Checking Django Project Structure...\n")
        self.check_project_structure()
        
        print("\n▶ Checking Key Files...\n")
        self.check_key_files()
        
        print("\n▶ Checking ML Model...\n")
        self.check_model_exists()
        
        print("\n▶ Checking Configuration...\n")
        self.check_settings_validity()
        self.check_powerbi_config()
        
        print("\n▶ Checking Assets...\n")
        self.check_static_files()
        self.check_templates()
        
        self.print_summary()
        
        # Return exit code
        return 0 if self.checks_failed == 0 else 1

if __name__ == '__main__':
    validator = SetupValidator()
    exit_code = validator.run_all_checks()
    sys.exit(exit_code)
