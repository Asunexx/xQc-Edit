# xQc Edit

xQc'nin yayın anlarından yapılmış dikey bir hayran kurgusunun (1080x1920, 60 fps) kodu. Kesmeler, kadrajlar, yazılar, efektler ve ses miksi Python ve FFmpeg ile kuruluyor.

*Code behind a vertical fan edit of xQc stream moments, cut and mixed with Python and FFmpeg. Unofficial, not affiliated with xQc.*

**Klipler, müzik ve bitmiş videolar depoda yok**, çünkü hakları başkalarına ait. Kod bu dosyalar olmadan çalışmaz; kurgunun nasıl yapıldığını göstermek için burada.

| Dosya | Görevi |
|---|---|
| `kurgu/zaman.py` | Bölümlerin zamanları |
| `kurgu/goruntu.py` | Plan listesi, kadraj, yazılar ve efektler |
| `kurgu/ses.py` | Konuşma, yankı ve müzik miksi |
| `kurgu/olc.py` | Her sözün yüksekliği ve müzikle farkı |
| `kurgu/hizala.py` | Aynı anın farklı kliplerdeki yerini bulma |
| `kurgu/dinlet.sh` | Miksi yapay zekâya dinletip yorum alma |
| `kurgu/v1` - `v3` | Önceki sürümler |

Kullanılanlar: Python 3, FFmpeg, `numpy`, `scipy`, `opencv-python`, `pillow`.
