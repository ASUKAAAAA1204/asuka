"""Offscreen component checks. No database or network access required."""
import os
import unittest
from unittest.mock import Mock

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

from PyQt6.QtWidgets import QApplication, QDialog

from gui.dialogs.login_dialog import LoginDialog


class LoginDialogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QApplication.instance() or QApplication([])

    def setUp(self):
        self.users = Mock()
        self.dialog = LoginDialog(self.users)
        self.addCleanup(self.dialog.close)

    def test_empty_input_stays_local(self):
        self.dialog.login()
        self.users.login.assert_not_called()
        self.assertTrue(self.dialog.status_label.text())

    def test_failure_keeps_dialog_unaccepted(self):
        self.users.login.return_value = {"success": False, "message": "Try again"}
        self.dialog.username_input.setText("sample")
        self.dialog.password_input.setText("incorrect")
        self.dialog.login()
        self.assertEqual(self.dialog.status_label.text(), "Try again")
        self.assertNotEqual(self.dialog.result(), QDialog.DialogCode.Accepted)

    def test_success_returns_user_result(self):
        result = {"success": True, "user": "sample"}
        self.users.login.return_value = result
        self.dialog.username_input.setText("sample")
        self.dialog.password_input.setText("fixture")
        self.dialog.login()
        self.users.login.assert_called_once_with("sample", "fixture")
        self.assertEqual(self.dialog.result(), QDialog.DialogCode.Accepted)
        self.assertEqual(self.dialog.login_result, result)
