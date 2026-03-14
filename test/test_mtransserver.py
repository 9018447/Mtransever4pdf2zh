import unittest
from unittest import mock
from pdf2zh.translator import MTransServerTranslator


class TestMTransServerTranslator(unittest.TestCase):
    def setUp(self):
        self.envs = {
            "MTRANSSERVER_ENDPOINT": "http://localhost:8989",
            "MTRANSSERVER_API_KEY": None,
        }

    def test_initialization(self):
        """测试初始化"""
        translator = MTransServerTranslator(
            lang_in="en",
            lang_out="zh",
            model="",
            envs=self.envs,
        )
        self.assertEqual(translator.name, "mtransserver")
        self.assertIn("google/language/translate/v2", translator.endpoint)

    def test_do_translate_success(self):
        """测试翻译成功"""
        translator = MTransServerTranslator(
            lang_in="en",
            lang_out="zh",
            model="",
            envs=self.envs,
        )

        # Mock 响应
        mock_response = mock.Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "data": {"translations": [{"translatedText": "你好世界"}]}
        }
        mock_response.raise_for_status = mock.Mock()

        with mock.patch.object(translator.session, "post", return_value=mock_response):
            result = translator.do_translate("Hello World")
            self.assertEqual(result, "你好世界")

    def test_lang_mapping(self):
        """测试语言映射"""
        translator = MTransServerTranslator(
            lang_in="en",
            lang_out="zh",  # 应该映射到 zh-CN
            model="",
            envs=self.envs,
        )
        self.assertEqual(translator.lang_out, "zh-CN")

    def test_endpoint_with_custom_api_key(self):
        """测试使用自定义 API key"""
        envs_with_key = {
            "MTRANSSERVER_ENDPOINT": "http://localhost:8989",
            "MTRANSSERVER_API_KEY": "test-key-123",
        }
        translator = MTransServerTranslator(
            lang_in="en",
            lang_out="zh",
            model="",
            envs=envs_with_key,
        )
        self.assertEqual(translator.headers["Authorization"], "Bearer test-key-123")

    def test_endpoint_with_custom_base_url(self):
        """测试使用自定义 endpoint"""
        custom_envs = {
            "MTRANSSERVER_ENDPOINT": "http://192.168.1.100:8080",
            "MTRANSSERVER_API_KEY": None,
        }
        translator = MTransServerTranslator(
            lang_in="en",
            lang_out="zh",
            model="",
            envs=custom_envs,
        )
        self.assertEqual(
            translator.endpoint,
            "http://192.168.1.100:8080/google/language/translate/v2",
        )


if __name__ == "__main__":
    unittest.main()
