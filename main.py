#!/usr/bin/env python3
"""
WordPress Yazı Yayınlama Scripti
"""

import os
from dotenv import load_dotenv
from wordpress_client import WordPressClient


def main():
    # .env dosyasından ayarları yükle
    load_dotenv()

    # WordPress bağlantı bilgileri
    site_url = os.getenv("WP_SITE_URL")
    username = os.getenv("WP_USERNAME")
    password = os.getenv("WP_PASSWORD")

    if not all([site_url, username, password]):
        print("Hata: .env dosyasında WP_SITE_URL, WP_USERNAME ve WP_PASSWORD tanımlı olmalı!")
        return

    # WordPress istemcisini oluştur
    wp = WordPressClient(site_url, username, password)

    # Bağlantıyı test et
    print("WordPress'e bağlanılıyor...")
    if wp.test_connection():
        print("✓ Bağlantı başarılı!")
        user_info = wp.get_user_info()
        if user_info:
            print(f"  Hoş geldin, {user_info.get('name', username)}!")
    else:
        print("✗ Bağlantı başarısız! Kullanıcı adı ve şifreyi kontrol edin.")
        print("  Not: WordPress'te Application Password kullanmanız gerekebilir.")
        return

    # Örnek yazı yayınla
    print("\n--- Yeni Yazı Yayınlama ---")
    result = wp.create_post(
        title="Test Yazısı - API ile Yayınlandı",
        content="""
        <p>Bu yazı Python ile WordPress REST API kullanılarak yayınlandı.</p>
        <p>API entegrasyonu başarıyla çalışıyor!</p>
        <h2>Özellikler</h2>
        <ul>
            <li>Yazı oluşturma</li>
            <li>Yazı güncelleme</li>
            <li>Yazı silme</li>
            <li>Kategori ve etiket desteği</li>
        </ul>
        """,
        status="publish"  # 'draft' yaparak taslak olarak kaydedebilirsiniz
    )

    if result["success"]:
        print(f"✓ {result['message']}")
        print(f"  Yazı ID: {result['post_id']}")
        print(f"  URL: {result['post_url']}")
    else:
        print(f"✗ Hata: {result.get('error', 'Bilinmeyen hata')}")


def publish_custom_post(title: str, content: str, status: str = "publish"):
    """Özel bir yazı yayınla"""
    load_dotenv()

    wp = WordPressClient(
        os.getenv("WP_SITE_URL"),
        os.getenv("WP_USERNAME"),
        os.getenv("WP_PASSWORD")
    )

    result = wp.create_post(title=title, content=content, status=status)
    return result


if __name__ == "__main__":
    main()
