# Katkıda Bulunma Rehberi

`tech-turkiye-awesome` listesine katkıda bulunmak istediğiniz için teşekkürler! Türkiye'deki teknoloji ekosistemini hep birlikte daha görünür kılabiliriz.

## Nasıl Katkıda Bulunabilirim?

1. **Depoyu Forklayın:** Sağ üst köşedeki "Fork" butonuna tıklayarak projeyi kendi hesabınıza kopyalayın.
2. **Değişikliklerinizi Yapın:** Uygun kategori altına yeni maddenizi ekleyin. Maddelerin alfabetik sırada olmasına özen gösterin.
3. **Doğrulayın ve Senkronize Edin:**
   ```bash
   python scripts/validate.py --fix     # format, alfabetik sıra, duplikasyon kontrolü
   python scripts/sync_ecosystem.py     # data/ecosystem.json ve istatistikleri günceller
   python scripts/link_checker.py       # (opsiyonel) bağlantıları kontrol eder
   ```
4. **Commit ve Push:** Değişikliklerinizi anlamlı bir commit mesajı ile kaydedin ve forkladığınız depoya pushlayın.
5. **Pull Request Açın:** Ana depoya geri dönerek "New Pull Request" butonuna tıklayın ve değişikliklerinizi gönderin.

## Madde Formatı

```markdown
* **[Şirket Adı](https://ornek.com/)** - Kısa, öz ve tarafsız açıklama.
```

## Dikkat Edilmesi Gerekenler

- Eklediğiniz bağlantıların çalışır durumda olduğundan emin olun.
- Tanımların kısa, öz ve tarafsız olmasına dikkat edin; açıklama nokta ile bitmelidir.
- Yerli teknoloji odağını koruyun.
- Aynı kategoride mükerrer kayıt eklemeyin.

Desteğiniz için teşekkürler! 🚀
