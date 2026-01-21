"""
WordPress REST API Client
Yazı yayınlamak için basit bir WordPress API istemcisi
"""

import requests
from requests.auth import HTTPBasicAuth
from typing import Optional, Dict, Any, List


class WordPressClient:
    """WordPress REST API ile iletişim kuran istemci sınıfı"""

    def __init__(self, site_url: str, username: str, password: str):
        """
        WordPress istemcisini başlat

        Args:
            site_url: WordPress site URL'i (örn: https://example.com)
            username: WordPress kullanıcı adı
            password: WordPress şifresi veya Application Password
        """
        self.site_url = site_url.rstrip('/')
        self.api_url = f"{self.site_url}/wp-json/wp/v2"
        self.auth = HTTPBasicAuth(username, password)
        self.session = requests.Session()
        self.session.auth = self.auth

    def test_connection(self) -> bool:
        """API bağlantısını test et"""
        try:
            response = self.session.get(f"{self.api_url}/users/me")
            return response.status_code == 200
        except requests.RequestException:
            return False

    def get_user_info(self) -> Optional[Dict[str, Any]]:
        """Giriş yapan kullanıcının bilgilerini al"""
        try:
            response = self.session.get(f"{self.api_url}/users/me")
            if response.status_code == 200:
                return response.json()
            return None
        except requests.RequestException:
            return None

    def create_post(
        self,
        title: str,
        content: str,
        status: str = "publish",
        categories: Optional[List[int]] = None,
        tags: Optional[List[int]] = None,
        excerpt: Optional[str] = None,
        featured_media: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Yeni bir yazı oluştur

        Args:
            title: Yazı başlığı
            content: Yazı içeriği (HTML destekler)
            status: Yazı durumu ('publish', 'draft', 'pending', 'private')
            categories: Kategori ID'leri listesi
            tags: Etiket ID'leri listesi
            excerpt: Yazı özeti
            featured_media: Öne çıkan görsel ID'si

        Returns:
            Oluşturulan yazının bilgileri veya hata mesajı
        """
        data = {
            "title": title,
            "content": content,
            "status": status
        }

        if categories:
            data["categories"] = categories
        if tags:
            data["tags"] = tags
        if excerpt:
            data["excerpt"] = excerpt
        if featured_media:
            data["featured_media"] = featured_media

        try:
            response = self.session.post(
                f"{self.api_url}/posts",
                json=data
            )

            if response.status_code == 201:
                post = response.json()
                return {
                    "success": True,
                    "post_id": post["id"],
                    "post_url": post["link"],
                    "message": "Yazı başarıyla yayınlandı!"
                }
            else:
                return {
                    "success": False,
                    "error": response.json().get("message", "Bilinmeyen hata"),
                    "status_code": response.status_code
                }
        except requests.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }

    def get_posts(self, per_page: int = 10, page: int = 1) -> List[Dict[str, Any]]:
        """Yazıları listele"""
        try:
            response = self.session.get(
                f"{self.api_url}/posts",
                params={"per_page": per_page, "page": page}
            )
            if response.status_code == 200:
                return response.json()
            return []
        except requests.RequestException:
            return []

    def get_categories(self) -> List[Dict[str, Any]]:
        """Kategorileri listele"""
        try:
            response = self.session.get(f"{self.api_url}/categories")
            if response.status_code == 200:
                return response.json()
            return []
        except requests.RequestException:
            return []

    def get_tags(self) -> List[Dict[str, Any]]:
        """Etiketleri listele"""
        try:
            response = self.session.get(f"{self.api_url}/tags")
            if response.status_code == 200:
                return response.json()
            return []
        except requests.RequestException:
            return []

    def update_post(self, post_id: int, **kwargs) -> Dict[str, Any]:
        """
        Mevcut bir yazıyı güncelle

        Args:
            post_id: Güncellenecek yazının ID'si
            **kwargs: Güncellenecek alanlar (title, content, status, vb.)
        """
        try:
            response = self.session.post(
                f"{self.api_url}/posts/{post_id}",
                json=kwargs
            )

            if response.status_code == 200:
                post = response.json()
                return {
                    "success": True,
                    "post_id": post["id"],
                    "message": "Yazı başarıyla güncellendi!"
                }
            else:
                return {
                    "success": False,
                    "error": response.json().get("message", "Bilinmeyen hata")
                }
        except requests.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }

    def delete_post(self, post_id: int, force: bool = False) -> Dict[str, Any]:
        """
        Bir yazıyı sil

        Args:
            post_id: Silinecek yazının ID'si
            force: True ise kalıcı olarak sil, False ise çöp kutusuna taşı
        """
        try:
            response = self.session.delete(
                f"{self.api_url}/posts/{post_id}",
                params={"force": force}
            )

            if response.status_code == 200:
                return {
                    "success": True,
                    "message": "Yazı başarıyla silindi!"
                }
            else:
                return {
                    "success": False,
                    "error": response.json().get("message", "Bilinmeyen hata")
                }
        except requests.RequestException as e:
            return {
                "success": False,
                "error": str(e)
            }
