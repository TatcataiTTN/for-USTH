# -*- coding: utf-8 -*-
"""Physics II, Lecture L08 (Optics deck 1, slides 1-43 of 43): the nature and propagation of light (reflection, refraction,
total internal reflection, dispersion, polarization and Malus's law)."""
from lec_lib import S, E

LECTURE = dict(id="L08", pages=43,
    title=("The nature and propagation of light: reflection, refraction, total internal reflection, dispersion, polarization",
           "Bản chất và sự truyền ánh sáng: phản xạ, khúc xạ, phản xạ toàn phần, tán sắc, phân cực"),
    chapter="Chapter 8 · Nature and propagation of light (Optics deck 1, slides 1–43) · Chương 8 · Bản chất và sự truyền ánh sáng (slide 1–43)",
    books="Young and Freedman ch. 33 · Halliday ch. 33",
    intro=(r"""This is the first optics lecture (Dr. Nguyen Mai-Chung). Slides 1–4 give the plan of the optics part (chapters 33–36) and of today's lecture. Slides 5–8 are about **the nature of light** (particle or wave, wavefronts and rays). Slides 9–20 are **reflection and refraction**: the index of refraction $n=c/v$, the law of reflection, **Snell's law** $n_a\sin\theta_a=n_b\sin\theta_b$, three quick tests and two worked examples. Slides 21–26 are **total internal reflection** (critical angle, Porro prisms, light pipes, the leaky periscope). Slides 27–28 are **dispersion** (prism, rainbow). Slides 29–37 are **polarization**: polarizing filters, the factor $\tfrac12$ for unpolarized light, **Malus's law** $I=I_{\max}\cos^2\phi$ and three quick tests. Slides 38–42 are five practice problems from Young and Freedman chapter 33, all solved below.

Plan: the two formulas that carry the whole chapter are Snell's law and Malus's law. Insist from the start that every angle is measured **from the normal**, and that the frequency of light never changes at an interface (only $v$ and $\lambda$ change). Solve the quick tests with the class before showing the answers, then do the practice problems as a tutorial.""",
           r"""Đây là bài quang học đầu tiên (TS. Nguyễn Mai-Chung). Slide 1–4 giới thiệu kế hoạch của phần quang học (chương 33–36) và của buổi học hôm nay. Slide 5–8 nói về **bản chất của ánh sáng** (hạt hay sóng, mặt sóng và tia sáng). Slide 9–20 là **phản xạ và khúc xạ**: chiết suất $n=c/v$, định luật phản xạ, **định luật Snell** $n_a\sin\theta_a=n_b\sin\theta_b$, ba câu hỏi nhanh và hai ví dụ có lời giải. Slide 21–26 là **phản xạ toàn phần** (góc tới hạn, lăng kính Porro, ống dẫn sáng, kính tiềm vọng bị rò nước). Slide 27–28 là **tán sắc** (lăng kính, cầu vồng). Slide 29–37 là **phân cực**: kính lọc phân cực, hệ số $\tfrac12$ cho ánh sáng không phân cực, **định luật Malus** $I=I_{\max}\cos^2\phi$ và ba câu hỏi nhanh. Slide 38–42 là năm bài luyện tập lấy từ chương 33 sách Young và Freedman, tất cả đều được giải dưới đây.

Kế hoạch: hai công thức gánh cả chương là định luật Snell và định luật Malus. Nhấn mạnh ngay từ đầu rằng mọi góc đều đo **từ pháp tuyến**, và tần số ánh sáng không bao giờ thay đổi khi qua mặt phân cách (chỉ $v$ và $\lambda$ thay đổi). Giải các câu hỏi nhanh cùng cả lớp trước khi xem đáp án, rồi làm các bài luyện tập như một buổi bài tập."""))

SLIDES = [
S(1, ("Optics: the nature and propagation of light", "Quang học: bản chất và sự truyền ánh sáng"),
  r"""Title page of the first optics lecture (Dr. Nguyen Mai-Chung, 9 December 2025). We leave electricity and magnetism and study light itself, which, as Maxwell showed, is an electromagnetic wave. The matching textbook chapter is Young and Freedman chapter 33.""",
  r"""Trang bìa của bài quang học đầu tiên (TS. Nguyễn Mai-Chung, 9 tháng 12 năm 2025). Ta rời điện và từ học để nghiên cứu chính ánh sáng, mà như Maxwell đã chỉ ra, là một sóng điện từ. Chương sách tương ứng là chương 33 sách Young và Freedman.""", 1),

S(2, ("Overview of the optics part", "Tổng quan phần quang học"),
  r"""Four chapters, each 3 h of lecture and 2 h of exercises: 33 nature and propagation of light, 34 geometric optics, 35 interference, 36 diffraction. Textbooks: Young and Freedman [1] and Halliday [2]. The lecturer ticks all four chapters (all of them are in the final exam), and the bracket says that the **list of exercises** is your homework; for chapter 33 it is problems 1, 2, 7, 11, 17, 23, 25, 27, 31, 35, 37, 41.""",
  r"""Bốn chương, mỗi chương 3 giờ lý thuyết và 2 giờ bài tập: 33 bản chất và sự truyền ánh sáng, 34 quang hình học, 35 giao thoa, 36 nhiễu xạ. Sách: Young và Freedman [1] và Halliday [2]. Giảng viên đánh dấu tích cả bốn chương (tất cả đều có trong đề thi cuối kỳ), và dấu ngoặc nói rằng **danh sách bài tập** là bài về nhà của bạn; với chương 33 đó là các bài 1, 2, 7, 11, 17, 23, 25, 27, 31, 35, 37, 41.""", 1),

S(3, ("Overview: today is chapter 33", "Tổng quan: hôm nay là chương 33"),
  r"""The same table, with chapter 33, **the nature and propagation of light**, now highlighted in red: this is today's topic.""",
  r"""Cùng bảng đó, nay chương 33, **bản chất và sự truyền ánh sáng**, được tô đỏ: đây là chủ đề hôm nay.""", 1),

S(4, ("Content of the lecture", "Nội dung bài giảng"),
  r"""Six parts: the nature of light, reflection and refraction, total internal reflection, dispersion, polarization, practice. The handwritten question next to part 1 sets the theme of the opening: is light a **particle** or a **wave**?""",
  r"""Sáu phần: bản chất ánh sáng, phản xạ và khúc xạ, phản xạ toàn phần, tán sắc, phân cực, luyện tập. Câu hỏi viết tay cạnh phần 1 đặt chủ đề cho phần mở đầu: ánh sáng là **hạt** hay **sóng**?""", 1),

S(5, ("A short history: particle or wave?", "Lược sử: hạt hay sóng?"),
  r"""Read the timeline from the bottom. Newton (1642–1727) thought light was a stream of particles. From 1665 wave properties were found (Grimaldi's diffraction; Huygens then built a wave theory of propagation). In the early 19th century Young's double-slit interference and Fresnel's work made the wave picture very persuasive. Maxwell (1873) predicted electromagnetic waves travelling at the speed of light, and Hertz (1887) produced and detected them: light is an electromagnetic wave.""",
  r"""Đọc trục thời gian từ dưới lên. Newton (1642–1727) cho rằng ánh sáng là một dòng hạt. Từ năm 1665 người ta phát hiện các tính chất sóng (nhiễu xạ của Grimaldi; sau đó Huygens xây dựng lý thuyết sóng về sự truyền ánh sáng). Đầu thế kỷ 19, thí nghiệm giao thoa hai khe của Young và công trình của Fresnel làm cho quan điểm sóng rất thuyết phục. Maxwell (1873) tiên đoán sóng điện từ truyền với tốc độ ánh sáng, và Hertz (1887) tạo ra và phát hiện được chúng: ánh sáng là sóng điện từ.""", 1),

S(6, ("Light: a wave that also shows particle properties", "Ánh sáng: một sóng nhưng cũng có tính chất hạt"),
  r"""The conclusion of the history: light **propagates** as an electromagnetic wave, with speed in vacuum $c=3\times10^8$ m/s (more precisely $2.998\times10^8$ m/s) and wavelength in vacuum $\lambda_0$, related to the frequency by $c=\lambda_0 f$. But in **emission and absorption** light shows particle properties (photons, studied in modern physics). This is the wave–particle duality. In this course, the propagation of light (reflection, refraction, interference, diffraction) is always described by the wave model; when obstacles are much larger than $\lambda$, we may simplify the wave to rays. Watch the units circled on the slide: $c$ in m/s, $\lambda$ in nm $=10^{-9}$ m.""",
  r"""Kết luận của phần lịch sử: ánh sáng **truyền đi** như một sóng điện từ, với tốc độ trong chân không $c=3\times10^8$ m/s (chính xác hơn là $2.998\times10^8$ m/s) và bước sóng trong chân không $\lambda_0$, liên hệ với tần số qua $c=\lambda_0 f$. Nhưng khi **phát xạ và hấp thụ**, ánh sáng thể hiện tính chất hạt (photon, sẽ học trong vật lý hiện đại). Đó là lưỡng tính sóng–hạt. Trong môn này, sự truyền ánh sáng (phản xạ, khúc xạ, giao thoa, nhiễu xạ) luôn được mô tả bằng mô hình sóng; khi vật cản lớn hơn nhiều so với $\lambda$, ta có thể đơn giản hóa sóng thành các tia. Chú ý đơn vị được khoanh trên slide: $c$ tính bằng m/s, $\lambda$ tính bằng nm $=10^{-9}$ m.""", 2,
  ex=[E(r"""Green light has frequency $f=5.45\times10^{14}$ Hz. What is its wavelength in vacuum? (Take $c=3.00\times10^8$ m/s.)""",
        r"""Ánh sáng xanh lục có tần số $f=5.45\times10^{14}$ Hz. Bước sóng của nó trong chân không là bao nhiêu? (Lấy $c=3.00\times10^8$ m/s.)""",
        r"""$\lambda_0\approx550$ nm""",
        r"""$\lambda_0=\dfrac{c}{f}=\dfrac{3.00\times10^8}{5.45\times10^{14}}=5.50\times10^{-7}$ m $=550$ nm, in the middle of the visible range (400–700 nm).""",
        r"""$\lambda_0=\dfrac{c}{f}=\dfrac{3.00\times10^8}{5.45\times10^{14}}=5.50\times10^{-7}$ m $=550$ nm, ở giữa vùng khả kiến (400–700 nm).""",
        chk="rel(3e8/5.45e14, 550e-9, 2e-3)")]),

S(7, ("Wavefronts and rays", "Mặt sóng và tia sáng"),
  r"""A drop falling on water makes ripples that spread out in circles: each circle is a **wavefront**. Around a point source we get circular wavefronts (spherical in three dimensions); far from the source, a small piece of a huge sphere looks flat, so we get **plane wavefronts**. The arrows drawn perpendicular to the wavefronts are the **rays**. The sketch in the corner: the Sun is so far away that its light reaches us as plane waves, which we draw as parallel rays hitting a surface.""",
  r"""Một giọt nước rơi xuống mặt nước tạo ra các gợn sóng lan ra thành vòng tròn: mỗi vòng tròn là một **mặt sóng**. Quanh một nguồn điểm ta có các mặt sóng tròn (mặt cầu trong không gian ba chiều); ở xa nguồn, một mẩu nhỏ của mặt cầu rất lớn trông phẳng, nên ta có **mặt sóng phẳng**. Các mũi tên vẽ vuông góc với mặt sóng là các **tia sáng**. Hình vẽ tay ở góc: Mặt Trời ở rất xa nên ánh sáng của nó đến ta dưới dạng sóng phẳng, mà ta vẽ thành các tia song song chiếu tới một bề mặt.""", 2),

S(8, ("Definitions: wavefront and ray", "Định nghĩa: mặt sóng và tia sáng"),
  r"""The overlay adds the definitions. A **wavefront** is the locus of points that vibrate with the same phase (for example all the crests). A **ray** has two readings: in the particle theory it is the path of a light particle; in the wave theory it is a line along the direction of propagation, perpendicular to the wavefronts. The wave viewpoint is the one we keep. Geometric optics (next chapter) works only with rays.""",
  r"""Lớp hiện thêm đưa ra các định nghĩa. **Mặt sóng** là tập hợp các điểm dao động cùng pha (ví dụ tất cả các đỉnh sóng). **Tia sáng** có hai cách hiểu: theo thuyết hạt, nó là quỹ đạo của một hạt ánh sáng; theo thuyết sóng, nó là đường chỉ phương truyền của sóng, vuông góc với các mặt sóng. Quan điểm sóng là quan điểm ta giữ lại. Quang hình học (chương sau) chỉ làm việc với các tia.""", 2),

S(9, ("Light at an interface: three rays", "Ánh sáng tại mặt phân cách: ba tia"),
  r"""Figure 2(a): light in material $a$ hits the boundary with material $b$. The numbers written by hand: (1) the incident ray, (2) the reflected ray that comes back into $a$, (3) the refracted ray that enters $b$. The dash-dotted line is the **normal**, perpendicular to the surface at the point of incidence.""",
  r"""Hình 2(a): ánh sáng trong môi trường $a$ tới mặt phân cách với môi trường $b$. Các số viết tay: (1) tia tới, (2) tia phản xạ quay lại môi trường $a$, (3) tia khúc xạ đi vào $b$. Đường gạch chấm là **pháp tuyến**, vuông góc với mặt phân cách tại điểm tới.""", 2),

S(10, ("Names of the rays and of the angles", "Tên các tia và các góc"),
  r"""The overlay adds Figure 2(b), a whole beam (a plane wave) partly reflected and partly refracted, and the vocabulary: incident ray and **angle of incidence** $\theta_a$, reflected ray and **angle of reflection** $\theta_r$, refracted ray and **angle of refraction** $\theta_b$. All three angles are measured **from the normal**, never from the surface: this is the most frequent mistake in exam problems.""",
  r"""Lớp hiện thêm đưa vào Hình 2(b), cả một chùm sáng (một sóng phẳng) bị phản xạ một phần và khúc xạ một phần, cùng với từ vựng: tia tới và **góc tới** $\theta_a$, tia phản xạ và **góc phản xạ** $\theta_r$, tia khúc xạ và **góc khúc xạ** $\theta_b$. Cả ba góc đều đo **từ pháp tuyến**, không bao giờ từ bề mặt: đây là lỗi hay gặp nhất trong các bài thi.""", 2),

S(11, ("Two kinds of reflecting surface", "Hai loại bề mặt phản xạ"),
  r"""The overlay adds Figures 2(c) and 2(d): parallel rays hitting a smooth surface and a rough surface. Ask the class what the difference is before revealing the names.""",
  r"""Lớp hiện thêm đưa vào Hình 2(c) và 2(d): các tia song song chiếu tới một bề mặt nhẵn và một bề mặt gồ ghề. Hãy hỏi lớp sự khác nhau là gì trước khi hiện tên gọi.""", 1),

S(12, ("Specular and diffuse reflection", "Phản xạ gương và phản xạ khuếch tán"),
  r"""**Specular reflection** (c): on a smooth surface all the normals are parallel, so parallel incident rays stay parallel after reflection; this gives mirror images. **Diffuse reflection** (d): on a rough surface the law of reflection still holds at every point, but the local normals point in random directions, so the reflected light goes everywhere. Diffuse reflection is why you can read a page or see the board from any seat. In this course "reflection" means specular reflection.""",
  r"""**Phản xạ gương** (c): trên bề mặt nhẵn mọi pháp tuyến đều song song, nên các tia tới song song vẫn song song sau khi phản xạ; điều này tạo ra ảnh qua gương. **Phản xạ khuếch tán** (d): trên bề mặt gồ ghề, định luật phản xạ vẫn đúng tại mỗi điểm, nhưng các pháp tuyến cục bộ hướng ngẫu nhiên nên ánh sáng phản xạ đi khắp nơi. Phản xạ khuếch tán là lý do bạn đọc được trang sách hay thấy được bảng từ bất kỳ chỗ ngồi nào. Trong môn này, "phản xạ" có nghĩa là phản xạ gương.""", 2,
  ex=[E(r"""In a classroom, every student can read the matte whiteboard, but the reflection of a ceiling lamp in a glossy whiteboard is seen only by a few students. Explain.""",
        r"""Trong lớp học, mọi sinh viên đều đọc được bảng trắng mờ, nhưng ảnh phản chiếu của một bóng đèn trần trên bảng trắng bóng chỉ một vài sinh viên nhìn thấy. Giải thích.""",
        (r"""Matte surface: diffuse reflection; glossy surface: specular reflection.""", r"""Bề mặt mờ: phản xạ khuếch tán; bề mặt bóng: phản xạ gương."""),
        r"""The matte board reflects diffusely: each small piece sends light in all directions, so every eye receives some of it. A glossy board reflects specularly: the light from the lamp leaves in a single direction fixed by $\theta_r=\theta_a$, so only the eyes placed along that direction see the glare.""",
        r"""Bảng mờ phản xạ khuếch tán: mỗi mẩu nhỏ gửi ánh sáng đi mọi hướng, nên mắt ai cũng nhận được một phần. Bảng bóng phản xạ gương: ánh sáng từ bóng đèn đi ra theo một hướng duy nhất xác định bởi $\theta_r=\theta_a$, nên chỉ những mắt đặt dọc theo hướng đó mới thấy chỗ lóa.""")]),

S(13, ("The index of refraction", "Chiết suất"),
  r"""Each material has an **index of refraction** $n=\dfrac{c}{v}$, where $v$ is the speed of light in the material. Since $v\le c$, $n\ge1$: $n=1$ in vacuum, $n\approx1.0003$ in air (we take 1.00), $1.33$ in water, about $1.5$ in glass. The handwritten lines: $n_a=c/v_a$ and $n_b=c/v_b$, so $n_a>n_b$ means $v_a<v_b$: a **larger index means slower light**. $n$ has no unit. Students often invert the ratio; check that the answer is larger than 1.""",
  r"""Mỗi chất có một **chiết suất** $n=\dfrac{c}{v}$, trong đó $v$ là tốc độ ánh sáng trong chất đó. Vì $v\le c$ nên $n\ge1$: $n=1$ trong chân không, $n\approx1.0003$ trong không khí (ta lấy 1.00), $1.33$ trong nước, khoảng $1.5$ trong thủy tinh. Các dòng viết tay: $n_a=c/v_a$ và $n_b=c/v_b$, nên $n_a>n_b$ nghĩa là $v_a<v_b$: **chiết suất lớn hơn thì ánh sáng chậm hơn**. $n$ không có đơn vị. Sinh viên hay đảo ngược tỉ số; hãy kiểm tra đáp số lớn hơn 1.""", 3,
  why=(r"""$n=c/v$ is used in every problem of chapters 33–35: in Snell's law, for the wavelength $\lambda=\lambda_0/n$ in a medium, and later for the optical path in thin films.""",
       r"""$n=c/v$ được dùng trong mọi bài của chương 33–35: trong định luật Snell, cho bước sóng $\lambda=\lambda_0/n$ trong môi trường, và sau này cho quang trình trong màng mỏng."""),
  ex=[E(r"""(a) Diamond has $n=2.42$. What is the speed of light in diamond? (b) Light travels at $2.00\times10^8$ m/s in a plastic. What is the index of the plastic? (Take $c=3.00\times10^8$ m/s.)""",
        r"""(a) Kim cương có $n=2.42$. Tốc độ ánh sáng trong kim cương là bao nhiêu? (b) Ánh sáng truyền với tốc độ $2.00\times10^8$ m/s trong một loại nhựa. Chiết suất của nhựa là bao nhiêu? (Lấy $c=3.00\times10^8$ m/s.)""",
        r"""(a) $v=1.24\times10^8$ m/s; (b) $n=1.50$""",
        r"""(a) $v=\dfrac cn=\dfrac{3.00\times10^8}{2.42}=1.24\times10^8$ m/s. (b) $n=\dfrac cv=\dfrac{3.00\times10^8}{2.00\times10^8}=1.50$ (no unit).""",
        r"""(a) $v=\dfrac cn=\dfrac{3.00\times10^8}{2.42}=1.24\times10^8$ m/s. (b) $n=\dfrac cv=\dfrac{3.00\times10^8}{2.00\times10^8}=1.50$ (không có đơn vị).""",
        chk=["rel(3e8/2.42, 1.24e8, 1e-2)", "rel(3e8/2.00e8, 1.50, 1e-3)"])]),

S(14, ("Setting up the laws: materials $a$ and $b$", "Chuẩn bị các định luật: môi trường $a$ và $b$"),
  r"""The standard figure: material $a$ (index $n_a$) on the incident side, material $b$ (index $n_b$) on the other side, the normal, and the three rays. The handwritten question: is $\theta_a$ equal to $\theta_b$? No: the reflected angle equals the incident angle, but the refracted angle is in general different ($\theta_a\ne\theta_b$), unless $n_a=n_b$ or the incidence is normal. The next slide gives the exact laws.""",
  r"""Hình chuẩn: môi trường $a$ (chiết suất $n_a$) ở phía tia tới, môi trường $b$ (chiết suất $n_b$) ở phía bên kia, pháp tuyến và ba tia. Câu hỏi viết tay: $\theta_a$ có bằng $\theta_b$ không? Không: góc phản xạ bằng góc tới, nhưng góc khúc xạ nói chung khác ($\theta_a\ne\theta_b$), trừ khi $n_a=n_b$ hoặc tia tới vuông góc. Slide sau cho các định luật chính xác.""", 2),

S(15, ("The laws of reflection and refraction", "Các định luật phản xạ và khúc xạ"),
  r"""Three statements, all experimental and all derivable from the wave picture:
- the incident, reflected and refracted rays and the normal lie in **the same plane** (the plane of incidence);
- **law of reflection**: $\theta_r=\theta_a$, independent of the materials and of the colour;
- **law of refraction (Snell's law)**: $n_a\sin\theta_a=n_b\sin\theta_b$.

Read Snell's law qualitatively: going into a larger index ($n_b>n_a$) the ray bends **towards** the normal ($\theta_b<\theta_a$); going into a smaller index it bends **away** from the normal. At normal incidence $\theta_a=0$ gives $\theta_b=0$. At the interface the frequency stays the same, while the speed and the wavelength change: $\lambda=\lambda_0/n$.""",
  r"""Ba phát biểu, đều từ thực nghiệm và đều suy ra được từ mô hình sóng:
- tia tới, tia phản xạ, tia khúc xạ và pháp tuyến nằm trong **cùng một mặt phẳng** (mặt phẳng tới);
- **định luật phản xạ**: $\theta_r=\theta_a$, không phụ thuộc vào môi trường và màu sắc;
- **định luật khúc xạ (định luật Snell)**: $n_a\sin\theta_a=n_b\sin\theta_b$.

Đọc định luật Snell theo kiểu định tính: khi đi vào môi trường chiết suất lớn hơn ($n_b>n_a$) tia bị lệch **lại gần** pháp tuyến ($\theta_b<\theta_a$); khi đi vào môi trường chiết suất nhỏ hơn tia lệch **ra xa** pháp tuyến. Khi tới vuông góc, $\theta_a=0$ cho $\theta_b=0$. Tại mặt phân cách tần số giữ nguyên, còn tốc độ và bước sóng thay đổi: $\lambda=\lambda_0/n$.""", 3,
  why=(r"""Snell's law is the single most used formula of the optics part: refraction problems, total internal reflection, lenses (chapter 34) and Brewster's angle all start from it. Typical errors: angle from the surface instead of the normal, and putting $n_a$ with $\theta_b$.""",
       r"""Định luật Snell là công thức được dùng nhiều nhất của phần quang học: bài khúc xạ, phản xạ toàn phần, thấu kính (chương 34) và góc Brewster đều xuất phát từ nó. Lỗi hay gặp: lấy góc từ bề mặt thay vì từ pháp tuyến, và ghép $n_a$ với $\theta_b$."""),
  ex=[E(r"""A parallel beam in air makes an angle of $40.0^\circ$ with the **surface** of a glass plate of index 1.60. Find (a) the angle between the reflected beam and the surface, (b) the angle between the refracted beam and the surface. (cf. Young and Freedman 33.7, numbers changed.)""",
        r"""Một chùm sáng song song trong không khí hợp với **bề mặt** một tấm thủy tinh chiết suất 1.60 một góc $40.0^\circ$. Tìm (a) góc giữa chùm phản xạ và bề mặt, (b) góc giữa chùm khúc xạ và bề mặt. (Xem Young và Freedman 33.7, đã đổi số.)""",
        (r"""(a) $40.0^\circ$; (b) $\theta_b=28.6^\circ$ from the normal, so $61.4^\circ$ with the surface""", r"""(a) $40.0^\circ$; (b) $\theta_b=28.6^\circ$ so với pháp tuyến, nên $61.4^\circ$ so với bề mặt"""),
        r"""Convert first: $\theta_a=90^\circ-40.0^\circ=50.0^\circ$ from the normal. (a) $\theta_r=\theta_a=50.0^\circ$ from the normal, i.e. $40.0^\circ$ with the surface. (b) $\sin\theta_b=\dfrac{1.00\sin50.0^\circ}{1.60}=0.479$, $\theta_b=28.6^\circ$ from the normal, so the refracted beam makes $90^\circ-28.6^\circ=61.4^\circ$ with the surface.""",
        r"""Đổi trước: $\theta_a=90^\circ-40.0^\circ=50.0^\circ$ tính từ pháp tuyến. (a) $\theta_r=\theta_a=50.0^\circ$ từ pháp tuyến, tức $40.0^\circ$ so với bề mặt. (b) $\sin\theta_b=\dfrac{1.00\sin50.0^\circ}{1.60}=0.479$, $\theta_b=28.6^\circ$ từ pháp tuyến, nên chùm khúc xạ hợp với bề mặt góc $90^\circ-28.6^\circ=61.4^\circ$.""",
        chk=["rel(asin(sin(50*pi/180)/1.60)*180/pi, 28.6, 2e-3)", "rel(90 - asin(sin(50*pi/180)/1.60)*180/pi, 61.4, 2e-3)"])]),

S(16, ("Quick test: compare $n_a$ and $n_b$", "Câu hỏi nhanh: so sánh $n_a$ và $n_b$"),
  r"""Ask the class, then use Snell's law $n_a\sin\theta_a=n_b\sin\theta_b$: the larger index goes with the **smaller** angle.
- Left figure: $\theta_a>\theta_b$ (the ray bends towards the normal), so $n_a<n_b$, as written in the red circle.
- Right figure: $\theta_a<\theta_b$, so $\sin\theta_a<\sin\theta_b$ and $n_a>n_b$ (the ray bends away from the normal).
- Bottom figure, normal incidence: $\theta_a=0$, so the reflected angle is $0$ (the light goes straight back) and the refracted angle is $0$ ($n_b\sin\theta_b=0$): the light goes straight through without bending, whatever the indices.""",
  r"""Hỏi lớp, rồi dùng định luật Snell $n_a\sin\theta_a=n_b\sin\theta_b$: chiết suất lớn hơn đi với góc **nhỏ hơn**.
- Hình trái: $\theta_a>\theta_b$ (tia lệch lại gần pháp tuyến), nên $n_a<n_b$, như ghi trong vòng tròn đỏ.
- Hình phải: $\theta_a<\theta_b$, nên $\sin\theta_a<\sin\theta_b$ và $n_a>n_b$ (tia lệch ra xa pháp tuyến).
- Hình dưới, tới vuông góc: $\theta_a=0$, nên góc phản xạ bằng $0$ (ánh sáng quay ngược lại) và góc khúc xạ bằng $0$ ($n_b\sin\theta_b=0$): ánh sáng đi thẳng qua không bị lệch, dù chiết suất là bao nhiêu.""", 3,
  ex=[E(r"""A ray goes from glass ($n=1.50$) into water ($n=1.33$) with an angle of incidence of $30.0^\circ$. Find the angle of refraction and say whether the ray bends towards or away from the normal.""",
        r"""Một tia sáng đi từ thủy tinh ($n=1.50$) vào nước ($n=1.33$) với góc tới $30.0^\circ$. Tìm góc khúc xạ và cho biết tia lệch lại gần hay ra xa pháp tuyến.""",
        (r"""$\theta_b=34.3^\circ$, away from the normal""", r"""$\theta_b=34.3^\circ$, lệch ra xa pháp tuyến"""),
        r"""$\sin\theta_b=\dfrac{n_a}{n_b}\sin\theta_a=\dfrac{1.50}{1.33}\times0.500=0.564$, so $\theta_b=34.3^\circ>30.0^\circ$. The light goes into a smaller index, so it bends away from the normal, as in the right-hand figure of the slide.""",
        r"""$\sin\theta_b=\dfrac{n_a}{n_b}\sin\theta_a=\dfrac{1.50}{1.33}\times0.500=0.564$, nên $\theta_b=34.3^\circ>30.0^\circ$. Ánh sáng đi vào môi trường chiết suất nhỏ hơn nên lệch ra xa pháp tuyến, như hình bên phải của slide.""",
        chk="rel(asin(1.50*sin(30*pi/180)/1.33)*180/pi, 34.3, 2e-3)")]),

S(17, ("Quick test: catch the fish with a spear", "Câu hỏi nhanh: bắt cá bằng xiên"),
  r"""Answer: aim **below** the apparent position. Light from the fish leaves the water into air, a smaller index, so it bends away from the normal. Your eye extends the ray that reaches it backwards in a straight line (the dashed line) and you see the fish higher, closer to the surface, than it really is. A spear travels in a straight line and does not refract, so you must aim below the image, towards the actual fish.""",
  r"""Đáp án: nhắm **thấp hơn** vị trí biểu kiến. Ánh sáng từ con cá đi ra khỏi nước vào không khí, môi trường chiết suất nhỏ hơn, nên lệch ra xa pháp tuyến. Mắt bạn kéo dài tia sáng tới mắt ngược lại theo đường thẳng (đường nét đứt) nên bạn thấy con cá cao hơn, gần mặt nước hơn thực tế. Cái xiên đi theo đường thẳng và không bị khúc xạ, nên bạn phải nhắm thấp hơn ảnh, về phía con cá thật.""", 2,
  ex=[E(r"""You see a fish along a line that makes $50.0^\circ$ with the vertical (in air). At what angle to the vertical does the light really travel in the water ($n=1.33$)? Is the fish deeper or shallower than it looks?""",
        r"""Bạn nhìn thấy một con cá theo một đường hợp với phương thẳng đứng góc $50.0^\circ$ (trong không khí). Trong nước ($n=1.33$), ánh sáng thực sự truyền theo góc bao nhiêu so với phương thẳng đứng? Con cá sâu hơn hay nông hơn so với vẻ ngoài?""",
        (r"""$35.2^\circ$ from the vertical; the fish is deeper than it looks""", r"""$35.2^\circ$ so với phương thẳng đứng; con cá ở sâu hơn so với vẻ ngoài"""),
        r"""The vertical is the normal to the water surface. Snell: $1.33\sin\theta_w=1.00\sin50.0^\circ$, $\sin\theta_w=0.576$, $\theta_w=35.2^\circ$. The real ray in the water is steeper than the line of sight, so it comes from a point deeper than where the line of sight seems to end: the fish is deeper, and the spear must be aimed lower.""",
        r"""Phương thẳng đứng là pháp tuyến của mặt nước. Snell: $1.33\sin\theta_w=1.00\sin50.0^\circ$, $\sin\theta_w=0.576$, $\theta_w=35.2^\circ$. Tia thật trong nước dốc hơn đường ngắm, nên nó xuất phát từ một điểm sâu hơn nơi đường ngắm có vẻ kết thúc: con cá ở sâu hơn, và phải nhắm xiên thấp hơn.""",
        chk="rel(asin(sin(50*pi/180)/1.33)*180/pi, 35.2, 2e-3)")]),

S(18, ("Quick test: catch the fish with a laser", "Câu hỏi nhanh: bắt cá bằng tia laser"),
  r"""Same picture, new question: with a laser you aim **directly at the apparent position**. The laser light is refracted at the water surface by the same Snell's law as the light coming from the fish, and light paths are **reversible**: a ray sent backwards along the path that reached your eye follows that path exactly, down to the actual fish. (The small difference of index between the laser colour and the fish's colours can be ignored.)""",
  r"""Cùng hình, câu hỏi mới: với tia laser bạn nhắm **thẳng vào vị trí biểu kiến**. Ánh sáng laser bị khúc xạ ở mặt nước theo cùng định luật Snell như ánh sáng đi ra từ con cá, và đường đi của ánh sáng có **tính thuận nghịch**: một tia gửi ngược lại theo đường đã tới mắt bạn sẽ đi đúng theo đường đó, xuống tới con cá thật. (Có thể bỏ qua sự khác biệt nhỏ về chiết suất giữa màu của laser và các màu của con cá.)""", 2),

S(19, ("Worked example: reflection and refraction, water to glass", "Ví dụ: phản xạ và khúc xạ từ nước vào thủy tinh"),
  r"""Young and Freedman Example 33.1. Material $a$ is water ($n_a=1.33$), material $b$ is glass ($n_b=1.52$), and $\theta_a=60.0^\circ$. Reflected ray: $\theta_r=\theta_a=60.0^\circ$. Refracted ray, by Snell's law as written by hand on the slide: $\sin\theta_b=\dfrac{n_a}{n_b}\sin\theta_a=\dfrac{1.33}{1.52}\times0.866=0.758$, so $\theta_b=49.3^\circ$. Check the physics: glass has the larger index, so the ray bends towards the normal and $49.3^\circ<60.0^\circ$. Remind students to set the calculator in degrees.""",
  r"""Ví dụ 33.1 sách Young và Freedman. Môi trường $a$ là nước ($n_a=1.33$), môi trường $b$ là thủy tinh ($n_b=1.52$), và $\theta_a=60.0^\circ$. Tia phản xạ: $\theta_r=\theta_a=60.0^\circ$. Tia khúc xạ, theo định luật Snell như viết tay trên slide: $\sin\theta_b=\dfrac{n_a}{n_b}\sin\theta_a=\dfrac{1.33}{1.52}\times0.866=0.758$, nên $\theta_b=49.3^\circ$. Kiểm tra vật lý: thủy tinh có chiết suất lớn hơn, nên tia lệch lại gần pháp tuyến và $49.3^\circ<60.0^\circ$. Nhắc sinh viên để máy tính ở chế độ độ.""", 3,
  why=(r"""This is the standard exam pattern: identify $n_a$, $\theta_a$ on the incident side, isolate $\sin\theta_b$, take the inverse sine, then check the direction of bending.""",
       r"""Đây là dạng bài thi chuẩn: xác định $n_a$, $\theta_a$ ở phía tia tới, rút ra $\sin\theta_b$, lấy arcsin, rồi kiểm tra chiều lệch của tia."""),
  ex=[E(r"""Same water–glass interface ($n_{\text{water}}=1.33$, $n_{\text{glass}}=1.52$). (a) Find the angle of refraction for a ray in water with $\theta_a=45.0^\circ$. (b) Now the light travels in the glass towards the water with an angle of incidence of $60.0^\circ$. Find the angle of refraction in the water.""",
        r"""Cùng mặt phân cách nước–thủy tinh ($n_{\text{nước}}=1.33$, $n_{\text{thủy tinh}}=1.52$). (a) Tìm góc khúc xạ của một tia trong nước có $\theta_a=45.0^\circ$. (b) Bây giờ ánh sáng đi trong thủy tinh về phía nước với góc tới $60.0^\circ$. Tìm góc khúc xạ trong nước.""",
        r"""(a) $38.2^\circ$; (b) $81.8^\circ$""",
        r"""(a) $\sin\theta_b=\dfrac{1.33}{1.52}\sin45.0^\circ=0.619$, $\theta_b=38.2^\circ$. (b) Now $n_a=1.52$, $n_b=1.33$: $\sin\theta_b=\dfrac{1.52}{1.33}\sin60.0^\circ=0.990$, $\theta_b=81.8^\circ$. The ray almost grazes the surface: we are close to the critical angle (slide 21).""",
        r"""(a) $\sin\theta_b=\dfrac{1.33}{1.52}\sin45.0^\circ=0.619$, $\theta_b=38.2^\circ$. (b) Bây giờ $n_a=1.52$, $n_b=1.33$: $\sin\theta_b=\dfrac{1.52}{1.33}\sin60.0^\circ=0.990$, $\theta_b=81.8^\circ$. Tia gần như là sát mặt phân cách: ta đã gần góc tới hạn (slide 21).""",
        chk=["rel(asin(1.33*sin(45*pi/180)/1.52)*180/pi, 38.2, 2e-3)", "rel(asin(1.52*sin(60*pi/180)/1.33)*180/pi, 81.8, 2e-3)"])]),

S(20, ("Index of refraction in the eye", "Chiết suất trong mắt"),
  r"""Young and Freedman Example 33.2 (marked HW). Red He–Ne laser light: $\lambda_0=633$ nm in air, $\lambda=474$ nm in the aqueous humor. The key fact: the **frequency does not change** when light enters a new medium, so $v=\lambda f$ and $c=\lambda_0f$ give $\lambda=\lambda_0/n$. Then:
- $n=\dfrac{\lambda_0}{\lambda}=\dfrac{633}{474}=1.34$ (about the index of water);
- $v=\dfrac cn=\dfrac{3.00\times10^8}{1.335}=2.25\times10^8$ m/s (with the rounded 1.34 you get $2.24\times10^8$ m/s);
- $f=\dfrac{c}{\lambda_0}=\dfrac{3.00\times10^8}{633\times10^{-9}}=4.74\times10^{14}$ Hz, the same in air and in the eye (check: $v/\lambda=2.25\times10^8/474\times10^{-9}=4.74\times10^{14}$ Hz).""",
  r"""Ví dụ 33.2 sách Young và Freedman (đánh dấu HW, bài về nhà). Ánh sáng đỏ của laser He–Ne: $\lambda_0=633$ nm trong không khí, $\lambda=474$ nm trong thủy dịch. Điều cốt lõi: **tần số không thay đổi** khi ánh sáng đi vào môi trường mới, nên $v=\lambda f$ và $c=\lambda_0f$ cho $\lambda=\lambda_0/n$. Khi đó:
- $n=\dfrac{\lambda_0}{\lambda}=\dfrac{633}{474}=1.34$ (xấp xỉ chiết suất của nước);
- $v=\dfrac cn=\dfrac{3.00\times10^8}{1.335}=2.25\times10^8$ m/s (với giá trị làm tròn 1.34 ta được $2.24\times10^8$ m/s);
- $f=\dfrac{c}{\lambda_0}=\dfrac{3.00\times10^8}{633\times10^{-9}}=4.74\times10^{14}$ Hz, như nhau trong không khí và trong mắt (kiểm tra: $v/\lambda=2.25\times10^8/474\times10^{-9}=4.74\times10^{14}$ Hz).""", 3,
  why=(r"""$\lambda=\lambda_0/n$ with $f$ unchanged is needed again in interference (thin films, chapter 35), where the wavelength inside the film decides the phase.""",
       r"""$\lambda=\lambda_0/n$ với $f$ không đổi sẽ cần lại trong giao thoa (màng mỏng, chương 35), nơi bước sóng bên trong màng quyết định pha."""),
  ex=[E(r"""Yellow sodium light has $\lambda_0=589$ nm in vacuum. It enters glass of index 1.52. Find its wavelength, speed and frequency in the glass. (Take $c=3.00\times10^8$ m/s.)""",
        r"""Ánh sáng vàng của natri có $\lambda_0=589$ nm trong chân không. Nó đi vào thủy tinh chiết suất 1.52. Tìm bước sóng, tốc độ và tần số của nó trong thủy tinh. (Lấy $c=3.00\times10^8$ m/s.)""",
        r"""$\lambda=388$ nm, $v=1.97\times10^8$ m/s, $f=5.09\times10^{14}$ Hz""",
        r"""$\lambda=\dfrac{\lambda_0}{n}=\dfrac{589}{1.52}=388$ nm; $v=\dfrac cn=\dfrac{3.00\times10^8}{1.52}=1.97\times10^8$ m/s; $f=\dfrac{c}{\lambda_0}=\dfrac{3.00\times10^8}{589\times10^{-9}}=5.09\times10^{14}$ Hz, unchanged by the glass. Check: $v/\lambda=1.97\times10^8/388\times10^{-9}\approx5.09\times10^{14}$ Hz.""",
        r"""$\lambda=\dfrac{\lambda_0}{n}=\dfrac{589}{1.52}=388$ nm; $v=\dfrac cn=\dfrac{3.00\times10^8}{1.52}=1.97\times10^8$ m/s; $f=\dfrac{c}{\lambda_0}=\dfrac{3.00\times10^8}{589\times10^{-9}}=5.09\times10^{14}$ Hz, không đổi khi vào thủy tinh. Kiểm tra: $v/\lambda=1.97\times10^8/388\times10^{-9}\approx5.09\times10^{14}$ Hz.""",
        chk=["rel(589e-9/1.52, 388e-9, 2e-3)", "rel(3e8/1.52, 1.97e8, 1e-2)", "rel(3e8/589e-9, 5.09e14, 2e-3)"])]),

S(21, ("Total internal reflection: four rays", "Phản xạ toàn phần: bốn tia"),
  r"""A point source in material $a$ sends rays towards material $b$ with $n_a>n_b$ (for example glass to air). Compare the refracted and incident angles:
- ray 1, normal incidence: no bending;
- ray 2: it bends away from the normal, $\theta_b>\theta_a$;
- ray 3: the refracted ray grazes the surface, $\theta_b=90^\circ$; this angle of incidence is the **critical angle** $\theta_{\text{crit}}$;
- ray 4: $\theta_a>\theta_{\text{crit}}$; Snell's law would need $\sin\theta_b>1$, impossible, so there is no refracted ray and **all** the light is reflected.

The derivation written on the right: put $\theta_b=90^\circ$ in Snell's law, $n_a\sin\theta_{\text{crit}}=n_b\sin90^\circ=n_b$, so $\sin\theta_{\text{crit}}=\dfrac{n_b}{n_a}$. (The crossed-out first try $\theta_{\text{crit}}=n_b/n_a$ forgot the sine.)""",
  r"""Một nguồn điểm trong môi trường $a$ phát các tia về phía môi trường $b$ với $n_a>n_b$ (ví dụ từ thủy tinh ra không khí). So sánh góc khúc xạ và góc tới:
- tia 1, tới vuông góc: không bị lệch;
- tia 2: lệch ra xa pháp tuyến, $\theta_b>\theta_a$;
- tia 3: tia khúc xạ đi sát mặt phân cách, $\theta_b=90^\circ$; góc tới này là **góc tới hạn** $\theta_{\text{crit}}$;
- tia 4: $\theta_a>\theta_{\text{crit}}$; định luật Snell sẽ đòi $\sin\theta_b>1$, không thể được, nên không có tia khúc xạ và **toàn bộ** ánh sáng bị phản xạ.

Phép suy ra viết bên phải: đặt $\theta_b=90^\circ$ vào định luật Snell, $n_a\sin\theta_{\text{crit}}=n_b\sin90^\circ=n_b$, nên $\sin\theta_{\text{crit}}=\dfrac{n_b}{n_a}$. (Lần thử đầu bị gạch $\theta_{\text{crit}}=n_b/n_a$ đã quên hàm sin.)""", 3,
  why=(r"""Total internal reflection explains optical fibres, prisms in binoculars and the sparkle of diamonds; exam questions ask for the critical angle or for the largest or smallest index that still gives total reflection.""",
       r"""Phản xạ toàn phần giải thích sợi quang, lăng kính trong ống nhòm và vẻ lấp lánh của kim cương; đề thi thường hỏi góc tới hạn hoặc chiết suất lớn nhất hay nhỏ nhất vẫn còn cho phản xạ toàn phần.""")),

S(22, ("The critical angle and the condition for total internal reflection", "Góc tới hạn và điều kiện phản xạ toàn phần"),
  r"""The rule: total internal reflection occurs when the light goes from a larger to a smaller index ($n_a>n_b$) **and** the angle of incidence satisfies $\theta_a\ge\theta_{\text{crit}}$, with $\sin\theta_{\text{crit}}=\dfrac{n_b}{n_a}$. Note: the slide prints "$\theta_{\text{crit}}=n_b/n_a$"; the correct form is $\sin\theta_{\text{crit}}=n_b/n_a$, as the lecturer corrected by hand. The handwritten memory aid: $\sin\theta_{\text{crit}}=\dfrac{n_{\text{small}}}{n_{\text{large}}}$, always less than 1. Going into a denser medium there is never total internal reflection.""",
  r"""Quy tắc: phản xạ toàn phần xảy ra khi ánh sáng đi từ môi trường chiết suất lớn sang môi trường chiết suất nhỏ ($n_a>n_b$) **và** góc tới thỏa mãn $\theta_a\ge\theta_{\text{crit}}$, với $\sin\theta_{\text{crit}}=\dfrac{n_b}{n_a}$. Lưu ý: slide in "$\theta_{\text{crit}}=n_b/n_a$"; dạng đúng là $\sin\theta_{\text{crit}}=n_b/n_a$, như giảng viên đã sửa tay. Mẹo nhớ viết tay: $\sin\theta_{\text{crit}}=\dfrac{n_{\text{nhỏ}}}{n_{\text{lớn}}}$, luôn nhỏ hơn 1. Khi đi vào môi trường chiết quang hơn thì không bao giờ có phản xạ toàn phần.""", 3,
  why=(r"""The two conditions ($n_a>n_b$ and $\theta_a\ge\theta_{\text{crit}}$) are both needed; many students forget the first one.""",
       r"""Cần cả hai điều kiện ($n_a>n_b$ và $\theta_a\ge\theta_{\text{crit}}$); nhiều sinh viên quên điều kiện thứ nhất."""),
  ex=[E(r"""The index of benzene is 1.80. What is the critical angle for light travelling in benzene towards a layer of air above it? (cf. Learning Support optics notes, example 2.)""",
        r"""Chiết suất của benzen là 1.80. Góc tới hạn đối với ánh sáng truyền trong benzen tới lớp không khí phía trên là bao nhiêu? (Xem tài liệu quang học của Learning Support, ví dụ 2.)""",
        r"""$\theta_{\text{crit}}=33.7^\circ$""",
        r"""Benzene is the larger index, so total reflection is possible. $\sin\theta_{\text{crit}}=\dfrac{1.00}{1.80}=0.556$, $\theta_{\text{crit}}=33.7^\circ$.""",
        r"""Benzen có chiết suất lớn hơn nên có thể có phản xạ toàn phần. $\sin\theta_{\text{crit}}=\dfrac{1.00}{1.80}=0.556$, $\theta_{\text{crit}}=33.7^\circ$.""",
        chk="rel(asin(1/1.80)*180/pi, 33.7, 2e-3)"),
      E(r"""A ray in a glass block ($n=1.52$) hits the top surface at $60.0^\circ$ from the normal. A layer of oil is put on the surface and the ray is still totally reflected. What is the largest possible index of the oil? (cf. Young and Freedman 33.41, numbers changed.)""",
        r"""Một tia sáng trong khối thủy tinh ($n=1.52$) tới mặt trên với góc $60.0^\circ$ so với pháp tuyến. Người ta phủ một lớp dầu lên mặt đó và tia vẫn bị phản xạ toàn phần. Chiết suất lớn nhất có thể của dầu là bao nhiêu? (Xem Young và Freedman 33.41, đã đổi số.)""",
        r"""$n_{\text{oil}}\le1.32$""",
        r"""Total reflection needs $\theta_a\ge\theta_{\text{crit}}$, i.e. $\sin60.0^\circ\ge\dfrac{n_{\text{oil}}}{1.52}$. So $n_{\text{oil}}\le1.52\sin60.0^\circ=1.52\times0.866=1.32$. A larger oil index would make the critical angle larger than $60^\circ$ and the light would leak into the oil.""",
        r"""Phản xạ toàn phần cần $\theta_a\ge\theta_{\text{crit}}$, tức $\sin60.0^\circ\ge\dfrac{n_{\text{dầu}}}{1.52}$. Vậy $n_{\text{dầu}}\le1.52\sin60.0^\circ=1.52\times0.866=1.32$. Chiết suất dầu lớn hơn sẽ làm góc tới hạn lớn hơn $60^\circ$ và ánh sáng sẽ lọt vào dầu.""",
        chk="rel(1.52*sin(60*pi/180), 1.32, 5e-3)")]),

S(23, ("Application: the Porro prism", "Ứng dụng: lăng kính Porro"),
  r"""A $45^\circ$–$45^\circ$–$90^\circ$ glass prism ($n=1.52$) in air. The light enters perpendicular to the long face, so it does not bend, and meets the first short face at $45^\circ$ from the normal. The critical angle, as written on the slide: $\theta_{\text{crit}}=\sin^{-1}(1/1.52)=41.1^\circ$. Since $45^\circ>41.1^\circ$, the light is totally reflected, and again at the second short face: it comes back antiparallel, shifted sideways. (In the notation of slide 22 the glass is the incident medium $a$ with $n_a=1.52$ and the air is $b$; the handwritten labels on this slide use the opposite letters.) Total reflection loses no light and never tarnishes, which is better than a metal mirror.""",
  r"""Một lăng kính thủy tinh $45^\circ$–$45^\circ$–$90^\circ$ ($n=1.52$) đặt trong không khí. Ánh sáng đi vào vuông góc với mặt dài nên không bị lệch, rồi gặp mặt ngắn thứ nhất với góc $45^\circ$ so với pháp tuyến. Góc tới hạn, như viết trên slide: $\theta_{\text{crit}}=\sin^{-1}(1/1.52)=41.1^\circ$. Vì $45^\circ>41.1^\circ$, ánh sáng bị phản xạ toàn phần, và lại như vậy ở mặt ngắn thứ hai: nó quay trở lại song song ngược chiều, bị dịch sang một bên. (Theo ký hiệu của slide 22, thủy tinh là môi trường tới $a$ với $n_a=1.52$ và không khí là $b$; các nhãn viết tay trên slide này dùng chữ cái ngược lại.) Phản xạ toàn phần không làm mất ánh sáng và không bao giờ bị xỉn, tốt hơn gương kim loại.""", 2),

S(24, ("Binoculars use Porro prisms", "Ống nhòm dùng lăng kính Porro"),
  r"""The overlay adds a pair of binoculars: in each half, two Porro prisms reflect the light four times by total internal reflection. This folds a long light path into a short tube and turns the image upright.""",
  r"""Lớp hiện thêm đưa vào một ống nhòm: trong mỗi nửa, hai lăng kính Porro phản xạ ánh sáng bốn lần bằng phản xạ toàn phần. Điều này gấp một quãng đường dài của ánh sáng vào một ống ngắn và làm ảnh đứng thẳng lại.""", 1),

S(25, ("Light trapped in a rod: optical fibres", "Ánh sáng bị giữ trong thanh: sợi quang"),
  r"""The overlay adds a bent transparent rod (marked HW). Each time the light hits the wall, the angles of incidence $\alpha$, $\beta$, $\gamma$ are larger than the critical angle, so the light is totally reflected and trapped until it leaves through the far end. This is the principle of **optical fibres** (internet cables, medical endoscopes). If the rod is bent too sharply, an angle of incidence becomes smaller than $\theta_{\text{crit}}$ and light leaks out. Real fibres have a core surrounded by a cladding of slightly smaller index.""",
  r"""Lớp hiện thêm đưa vào một thanh trong suốt bị uốn cong (đánh dấu HW, bài về nhà). Mỗi lần ánh sáng chạm thành, các góc tới $\alpha$, $\beta$, $\gamma$ đều lớn hơn góc tới hạn, nên ánh sáng bị phản xạ toàn phần và bị giữ lại cho tới khi ra khỏi đầu kia. Đó là nguyên lý của **sợi quang** (cáp internet, ống nội soi y tế). Nếu thanh bị uốn quá gắt, một góc tới trở nên nhỏ hơn $\theta_{\text{crit}}$ và ánh sáng lọt ra ngoài. Sợi quang thực tế có lõi được bao bởi lớp vỏ có chiết suất nhỏ hơn một chút.""", 2,
  ex=[E(r"""An optical fibre has a core of index 1.62 and a cladding of index 1.52. What is the critical angle at the core–cladding boundary?""",
        r"""Một sợi quang có lõi chiết suất 1.62 và lớp vỏ chiết suất 1.52. Góc tới hạn tại mặt phân cách lõi–vỏ là bao nhiêu?""",
        r"""$\theta_{\text{crit}}=69.8^\circ$""",
        r"""Light goes from the core (larger index) to the cladding: $\sin\theta_{\text{crit}}=\dfrac{1.52}{1.62}=0.938$, $\theta_{\text{crit}}=69.8^\circ$. Only rays that travel nearly along the fibre (angle of incidence above $69.8^\circ$ at the wall) are guided.""",
        r"""Ánh sáng đi từ lõi (chiết suất lớn hơn) sang vỏ: $\sin\theta_{\text{crit}}=\dfrac{1.52}{1.62}=0.938$, $\theta_{\text{crit}}=69.8^\circ$. Chỉ những tia đi gần như dọc theo sợi (góc tới ở thành lớn hơn $69.8^\circ$) mới được dẫn đi.""",
        chk="rel(asin(1.52/1.62)*180/pi, 69.8, 2e-3)")]),

S(26, ("Quick test: the leaky periscope", "Câu hỏi nhanh: kính tiềm vọng bị rò nước"),
  r"""Young and Freedman Conceptual Example 33.4. A submarine periscope uses two Porro-type prisms ($n=1.52$) with total reflection at $45^\circ$. In air it works because $45^\circ>41.1^\circ$. If water ($n=1.33$) covers the bottom prism, the outside medium changes: $\theta_{\text{crit}}=\sin^{-1}\left(\dfrac{1.33}{1.52}\right)=61.0^\circ$, as written in green. Now $45^\circ<61.0^\circ$, so there is no total reflection: most of the light refracts out of the prism into the water and the periscope no longer works. (The "5' break" note on the slide is a five-minute pause.)""",
  r"""Ví dụ khái niệm 33.4 sách Young và Freedman. Kính tiềm vọng của tàu ngầm dùng hai lăng kính kiểu Porro ($n=1.52$) phản xạ toàn phần ở góc $45^\circ$. Trong không khí kính hoạt động vì $45^\circ>41.1^\circ$. Nếu nước ($n=1.33$) phủ lăng kính phía dưới, môi trường bên ngoài thay đổi: $\theta_{\text{crit}}=\sin^{-1}\left(\dfrac{1.33}{1.52}\right)=61.0^\circ$, như viết bằng mực xanh. Bây giờ $45^\circ<61.0^\circ$, nên không có phản xạ toàn phần: phần lớn ánh sáng khúc xạ ra khỏi lăng kính vào nước và kính tiềm vọng không dùng được nữa. (Ghi chú "5' break" trên slide là giờ nghỉ năm phút.)""", 3,
  why=(r"""The critical angle depends on **both** media: the same prism can reflect totally in air and fail in water.""",
       r"""Góc tới hạn phụ thuộc vào **cả hai** môi trường: cùng một lăng kính có thể phản xạ toàn phần trong không khí nhưng không còn như vậy trong nước."""),
  ex=[E(r"""What is the smallest index a $45^\circ$–$45^\circ$–$90^\circ$ prism must have so that the periscope still works when the prism is under water ($n=1.33$)?""",
        r"""Lăng kính $45^\circ$–$45^\circ$–$90^\circ$ phải có chiết suất nhỏ nhất là bao nhiêu để kính tiềm vọng vẫn hoạt động khi lăng kính ở dưới nước ($n=1.33$)?""",
        r"""$n\ge1.88$""",
        r"""We need $45^\circ\ge\theta_{\text{crit}}$, i.e. $\sin45^\circ\ge\dfrac{1.33}{n}$, so $n\ge\dfrac{1.33}{\sin45^\circ}=\dfrac{1.33}{0.707}=1.88$. Ordinary glass (1.52) is far too low; a very dense flint glass or a material like zircon would be needed.""",
        r"""Ta cần $45^\circ\ge\theta_{\text{crit}}$, tức $\sin45^\circ\ge\dfrac{1.33}{n}$, nên $n\ge\dfrac{1.33}{\sin45^\circ}=\dfrac{1.33}{0.707}=1.88$. Thủy tinh thông thường (1.52) quá thấp; cần thủy tinh flint rất đặc hoặc vật liệu như zircon.""",
        chk="rel(1.33/sin(45*pi/180), 1.88, 2e-3)")]),

S(27, ("Dispersion: the index depends on wavelength", "Tán sắc: chiết suất phụ thuộc bước sóng"),
  r"""**Dispersion** is the dependence of the wave speed and of the index of refraction on the wavelength. The graph shows $n$ against the vacuum wavelength for six transparent materials: every curve goes **down** as $\lambda$ goes up. For silicate flint glass, $n$ falls from about 1.66 at 400 nm to about 1.61 at 700 nm; fluorite changes much less (about 1.44 to 1.43). In vacuum $n_0=1$ and $c=3\times10^8$ m/s for all wavelengths: no dispersion. In a material, $v=c/n$ depends on $\lambda$; the handwritten arrows: $\lambda\uparrow$, $n\downarrow$, $v\uparrow$, so red light travels faster in glass than violet light.""",
  r"""**Tán sắc** là sự phụ thuộc của tốc độ sóng và chiết suất vào bước sóng. Đồ thị cho $n$ theo bước sóng trong chân không của sáu chất trong suốt: mọi đường cong đều **đi xuống** khi $\lambda$ tăng. Với thủy tinh flint silicat, $n$ giảm từ khoảng 1.66 ở 400 nm xuống khoảng 1.61 ở 700 nm; fluorit thay đổi ít hơn nhiều (khoảng 1.44 xuống 1.43). Trong chân không $n_0=1$ và $c=3\times10^8$ m/s với mọi bước sóng: không có tán sắc. Trong vật chất, $v=c/n$ phụ thuộc vào $\lambda$; các mũi tên viết tay: $\lambda\uparrow$, $n\downarrow$, $v\uparrow$, nên trong thủy tinh ánh sáng đỏ đi nhanh hơn ánh sáng tím.""", 3,
  why=(r"""Dispersion problems combine Snell's law for two colours: one index per colour, then compare the angles or the speeds.""",
       r"""Bài tán sắc kết hợp định luật Snell cho hai màu: mỗi màu một chiết suất, rồi so sánh góc hoặc tốc độ."""),
  ex=[E(r"""White light strikes a glass sheet at $60.0^\circ$ from the normal (in air). Red light makes $35.0^\circ$ with the normal in the glass, violet light $34.2^\circ$. Find (a) the indices of the glass for red and violet, (b) the speeds of red and violet light in the glass. (cf. Young and Freedman 33.25, numbers changed; $c=3.00\times10^8$ m/s.)""",
        r"""Ánh sáng trắng chiếu tới một tấm thủy tinh với góc $60.0^\circ$ so với pháp tuyến (trong không khí). Ánh sáng đỏ hợp với pháp tuyến trong thủy tinh góc $35.0^\circ$, ánh sáng tím góc $34.2^\circ$. Tìm (a) chiết suất của thủy tinh đối với màu đỏ và màu tím, (b) tốc độ của ánh sáng đỏ và tím trong thủy tinh. (Xem Young và Freedman 33.25, đã đổi số; $c=3.00\times10^8$ m/s.)""",
        r"""(a) $n_{\text{red}}=1.51$, $n_{\text{violet}}=1.54$; (b) $v_{\text{red}}=1.99\times10^8$ m/s, $v_{\text{violet}}=1.95\times10^8$ m/s""",
        r"""(a) Snell with $n_{\text{air}}=1.00$: $n=\dfrac{\sin60.0^\circ}{\sin\theta_b}$. Red: $\dfrac{0.866}{0.574}=1.51$; violet: $\dfrac{0.866}{0.562}=1.54$. Violet is bent more, so its index is larger. (b) $v=c/n$: red $\dfrac{3.00\times10^8}{1.510}=1.99\times10^8$ m/s, violet $\dfrac{3.00\times10^8}{1.541}=1.95\times10^8$ m/s.""",
        r"""(a) Định luật Snell với $n_{\text{kk}}=1.00$: $n=\dfrac{\sin60.0^\circ}{\sin\theta_b}$. Đỏ: $\dfrac{0.866}{0.574}=1.51$; tím: $\dfrac{0.866}{0.562}=1.54$. Màu tím bị lệch nhiều hơn nên chiết suất lớn hơn. (b) $v=c/n$: đỏ $\dfrac{3.00\times10^8}{1.510}=1.99\times10^8$ m/s, tím $\dfrac{3.00\times10^8}{1.541}=1.95\times10^8$ m/s.""",
        chk=["rel(sin(60*pi/180)/sin(35*pi/180), 1.51, 2e-3)", "rel(sin(60*pi/180)/sin(34.2*pi/180), 1.54, 2e-3)",
             "rel(3e8*sin(35*pi/180)/sin(60*pi/180), 1.99e8, 2e-3)", "rel(3e8*sin(34.2*pi/180)/sin(60*pi/180), 1.95e8, 2e-3)"])]),

S(28, ("Dispersion by a prism; rainbows", "Tán sắc qua lăng kính; cầu vồng"),
  r"""A prism separates white light because each colour has its own index, so each colour is refracted by a different angle at both faces. The handwritten question: $\lambda_{\text{violet}}<\lambda_{\text{red}}$, so $n_{\text{violet}}>n_{\text{red}}$ and violet is deviated **most**, red least, as on the picture. A **rainbow** is the same effect in raindrops: sunlight is refracted entering a drop, reflected once inside, and refracted again leaving it; the primary bow is about $42^\circ$ from the point opposite the Sun, red on the outside. The fainter secondary bow in the photo (two internal reflections, about $51^\circ$) has its colours in the reverse order.""",
  r"""Lăng kính tách ánh sáng trắng vì mỗi màu có chiết suất riêng, nên mỗi màu bị khúc xạ một góc khác nhau ở cả hai mặt. Câu hỏi viết tay: $\lambda_{\text{tím}}<\lambda_{\text{đỏ}}$, nên $n_{\text{tím}}>n_{\text{đỏ}}$ và màu tím bị lệch **nhiều nhất**, màu đỏ ít nhất, như trên hình. **Cầu vồng** là cùng hiện tượng trong các giọt mưa: ánh sáng Mặt Trời khúc xạ khi đi vào giọt nước, phản xạ một lần bên trong, rồi khúc xạ lần nữa khi đi ra; cầu vồng chính nằm khoảng $42^\circ$ so với điểm đối diện Mặt Trời, màu đỏ ở ngoài. Cầu vồng phụ mờ hơn trong ảnh (hai lần phản xạ bên trong, khoảng $51^\circ$) có thứ tự màu ngược lại.""", 2,
  ex=[E(r"""A narrow beam of white light in air hits a glass surface at $50.0^\circ$ from the normal. The glass has $n_{\text{red}}=1.512$ and $n_{\text{violet}}=1.530$. What is the angle between the red and violet refracted rays inside the glass?""",
        r"""Một chùm hẹp ánh sáng trắng trong không khí chiếu tới mặt thủy tinh với góc $50.0^\circ$ so với pháp tuyến. Thủy tinh có $n_{\text{đỏ}}=1.512$ và $n_{\text{tím}}=1.530$. Góc giữa tia khúc xạ đỏ và tia khúc xạ tím trong thủy tinh là bao nhiêu?""",
        r"""$\Delta\theta\approx0.40^\circ$""",
        r"""Red: $\sin\theta_r=\dfrac{\sin50.0^\circ}{1.512}=0.50663$, $\theta_r=30.440^\circ$. Violet: $\sin\theta_v=\dfrac{\sin50.0^\circ}{1.530}=0.50068$, $\theta_v=30.045^\circ$. $\Delta\theta=30.440^\circ-30.045^\circ=0.395^\circ\approx0.40^\circ$; violet is closer to the normal (bent more). Keep five significant figures in the intermediate values, otherwise the small difference is lost.""",
        r"""Đỏ: $\sin\theta_r=\dfrac{\sin50.0^\circ}{1.512}=0.50663$, $\theta_r=30.440^\circ$. Tím: $\sin\theta_v=\dfrac{\sin50.0^\circ}{1.530}=0.50068$, $\theta_v=30.045^\circ$. $\Delta\theta=30.440^\circ-30.045^\circ=0.395^\circ\approx0.40^\circ$; tia tím gần pháp tuyến hơn (bị lệch nhiều hơn). Giữ năm chữ số có nghĩa ở các giá trị trung gian, nếu không hiệu nhỏ này sẽ bị mất.""",
        chk="rel(asin(sin(50*pi/180)/1.512)*180/pi - asin(sin(50*pi/180)/1.530)*180/pi, 0.40, 2e-2)")]),

S(29, ("Polarization of transverse waves", "Sự phân cực của sóng ngang"),
  r"""Polarization is a property of all **transverse** waves (longitudinal waves such as sound cannot be polarized). Figure 1: a wave on a string travelling along $x$ with displacement along $y$, a **$y$-polarized** wave. Figure 2: displacement along $z$, a **$z$-polarized** wave. Figure 3: a barrier with a vertical slot lets only the $y$-component through: the slot is a **polarizer**. For light, the direction of polarization is the direction of the electric field $\vec E$.""",
  r"""Phân cực là tính chất của mọi sóng **ngang** (sóng dọc như âm thanh không thể bị phân cực). Hình 1: sóng trên dây truyền theo $x$ với độ dời theo $y$, một sóng **phân cực theo $y$**. Hình 2: độ dời theo $z$, một sóng **phân cực theo $z$**. Hình 3: một tấm chắn có khe thẳng đứng chỉ cho thành phần $y$ đi qua: khe đó là một **bộ phân cực**. Với ánh sáng, phương phân cực là phương của điện trường $\vec E$.""", 2),

S(30, ("Polarizing filters (Polaroid)", "Kính lọc phân cực (Polaroid)"),
  r"""**Unpolarized light** (natural light from the Sun or a lamp) has $\vec E$ in all transverse directions at random, drawn as the star of arrows. A Polaroid filter has a **polarizing axis** (here vertical, $Oy$): it almost completely absorbs the component of $\vec E$ perpendicular to the axis and transmits the component along it, so the transmitted light is **linearly polarized** along the axis. A real filter also absorbs a little of the vertical component; an **ideal** polarizer transmits 100% of the parallel component and 0% of the perpendicular one. The sketch on the right: a field at $30^\circ$ from the axis passes only its component $E\cos30^\circ$.""",
  r"""**Ánh sáng không phân cực** (ánh sáng tự nhiên từ Mặt Trời hay bóng đèn) có $\vec E$ theo mọi phương ngang một cách ngẫu nhiên, vẽ thành ngôi sao các mũi tên. Kính lọc Polaroid có một **trục phân cực** (ở đây thẳng đứng, $Oy$): nó hấp thụ gần như hoàn toàn thành phần của $\vec E$ vuông góc với trục và cho thành phần dọc theo trục đi qua, nên ánh sáng truyền qua bị **phân cực thẳng** theo trục. Kính lọc thực tế cũng hấp thụ một ít thành phần thẳng đứng; bộ phân cực **lý tưởng** cho qua 100% thành phần song song và 0% thành phần vuông góc. Hình vẽ bên phải: một điện trường lệch $30^\circ$ so với trục chỉ cho qua thành phần $E\cos30^\circ$.""", 2),

S(31, ("Experiment: one polarizer and a photocell", "Thí nghiệm: một bộ phân cực và một tế bào quang điện"),
  r"""Set-up: unpolarized light, a polarizer that can be rotated by an angle $\alpha$, and a photocell that measures the transmitted intensity. The transmitted light is linearly polarized parallel to the axis. Ask: does the reading change as we rotate the polarizer, and what fraction of the light gets through?""",
  r"""Bố trí: ánh sáng không phân cực, một bộ phân cực có thể xoay một góc $\alpha$, và một tế bào quang điện đo cường độ ánh sáng truyền qua. Ánh sáng truyền qua bị phân cực thẳng song song với trục. Hỏi: số đo có thay đổi khi ta xoay bộ phân cực không, và bao nhiêu phần ánh sáng đi qua được?""", 1),

S(32, ("Unpolarized light through one polarizer: $I_1=\\tfrac12I_0$", "Ánh sáng không phân cực qua một bộ phân cực: $I_1=\\tfrac12I_0$"),
  r"""The answers revealed: the transmitted intensity is **the same for all orientations** (unpolarized light has no preferred direction) and it is **half** the incident intensity: $I_1=\tfrac12I_0$. Why one half: the intensity is proportional to $E^2$; a field at angle $\phi$ to the axis transmits $E^2\cos^2\phi$, and the average of $\cos^2\phi$ over all directions is $\tfrac12$. Note on the board sketch: when you split the field into two perpendicular components, project the **amplitude** and square it for the intensity, $I_0\cos^2 60^\circ+I_0\cos^2 30^\circ=\tfrac14I_0+\tfrac34I_0=I_0$; adding $I_0\cos60^\circ+I_0\cos30^\circ$ would give more than $I_0$.""",
  r"""Các đáp án được hiện ra: cường độ truyền qua **như nhau với mọi hướng** (ánh sáng không phân cực không có phương ưu tiên) và bằng **một nửa** cường độ tới: $I_1=\tfrac12I_0$. Vì sao là một nửa: cường độ tỉ lệ với $E^2$; một điện trường lệch góc $\phi$ so với trục cho qua $E^2\cos^2\phi$, và trung bình của $\cos^2\phi$ theo mọi phương là $\tfrac12$. Lưu ý về hình vẽ trên bảng: khi tách điện trường thành hai thành phần vuông góc, hãy chiếu **biên độ** rồi bình phương để có cường độ, $I_0\cos^2 60^\circ+I_0\cos^2 30^\circ=\tfrac14I_0+\tfrac34I_0=I_0$; cộng $I_0\cos60^\circ+I_0\cos30^\circ$ sẽ cho kết quả lớn hơn $I_0$.""", 3,
  why=(r"""The first polarizer in every multi-filter problem gives the factor $\tfrac12$ (if the light is unpolarized); Malus's $\cos^2$ is used only from the second filter on.""",
       r"""Bộ phân cực đầu tiên trong mọi bài nhiều kính lọc cho hệ số $\tfrac12$ (nếu ánh sáng không phân cực); hệ số $\cos^2$ của Malus chỉ dùng từ kính lọc thứ hai trở đi."""),
  ex=[E(r"""Unpolarized light of intensity $I_0$ passes through two ideal polarizers. The axis of the first makes $50.0^\circ$ with the vertical; the axis of the second is horizontal. What intensity comes out? (cf. Young and Freedman 33.27, numbers changed.)""",
        r"""Ánh sáng không phân cực cường độ $I_0$ đi qua hai bộ phân cực lý tưởng. Trục của bộ thứ nhất hợp với phương thẳng đứng góc $50.0^\circ$; trục của bộ thứ hai nằm ngang. Cường độ ló ra là bao nhiêu? (Xem Young và Freedman 33.27, đã đổi số.)""",
        r"""$I\approx0.293\,I_0$""",
        r"""After the first filter: $I_1=\tfrac12I_0$, polarized at $50.0^\circ$ from the vertical. The angle between the two axes is $90.0^\circ-50.0^\circ=40.0^\circ$ (not $50^\circ$, not $90^\circ$). Malus: $I_2=\tfrac12I_0\cos^240.0^\circ=0.5\times0.587\,I_0=0.293\,I_0$.""",
        r"""Sau kính lọc thứ nhất: $I_1=\tfrac12I_0$, phân cực lệch $50.0^\circ$ so với phương thẳng đứng. Góc giữa hai trục là $90.0^\circ-50.0^\circ=40.0^\circ$ (không phải $50^\circ$, không phải $90^\circ$). Malus: $I_2=\tfrac12I_0\cos^240.0^\circ=0.5\times0.587\,I_0=0.293\,I_0$.""",
        chk="rel(Rational(1,2)*cos(40*pi/180)**2, 0.293, 2e-3)")]),

S(33, ("Polarizer and analyzer", "Bộ phân cực và bộ phân tích"),
  r"""Now a second filter, the **analyzer**, follows the polarizer. After the polarizer the light is linearly polarized along the polarizer axis, with intensity $I_1=\tfrac12I_0$ (handwritten question $I_1=?$). This field $\vec E$ makes an angle $\phi$ with the analyzer axis; split it into $E_\parallel=E\cos\phi$ along the analyzer axis and $E_\perp=E\sin\phi$ across it. The analyzer transmits only $E_\parallel$. Ask the class for $I_2$ before the next slide.""",
  r"""Bây giờ một kính lọc thứ hai, **bộ phân tích**, đặt sau bộ phân cực. Sau bộ phân cực, ánh sáng bị phân cực thẳng theo trục của bộ phân cực, với cường độ $I_1=\tfrac12I_0$ (câu hỏi viết tay $I_1=?$). Điện trường $\vec E$ này hợp với trục của bộ phân tích một góc $\phi$; tách nó thành $E_\parallel=E\cos\phi$ dọc theo trục bộ phân tích và $E_\perp=E\sin\phi$ vuông góc với trục. Bộ phân tích chỉ cho $E_\parallel$ đi qua. Hỏi lớp $I_2$ trước khi sang slide sau.""", 2),

S(34, ("Malus's law", "Định luật Malus"),
  r"""Since the intensity is proportional to the square of the amplitude, $I\propto E_\parallel^2=E^2\cos^2\phi$, which gives **Malus's law**
$$I=I_{\max}\cos^2\phi .$$
$I_{\max}$ is the intensity of the polarized light that reaches the analyzer (here $I_1=\tfrac12I_0$), transmitted when $\phi=0$ since $\cos0^\circ=1$. $\phi$ is the angle between the polarization direction of the incoming light and the analyzer axis (the slide's "angle of between light and polarizing axis" means this). So $I_2=\tfrac12I_0\cos^2\phi$; for **crossed** filters ($\phi=90^\circ$) nothing passes. Malus's law applies only to light that is already polarized.""",
  r"""Vì cường độ tỉ lệ với bình phương biên độ, $I\propto E_\parallel^2=E^2\cos^2\phi$, ta có **định luật Malus**
$$I=I_{\max}\cos^2\phi .$$
$I_{\max}$ là cường độ của ánh sáng phân cực tới bộ phân tích (ở đây $I_1=\tfrac12I_0$), truyền qua hết khi $\phi=0$ vì $\cos0^\circ=1$. $\phi$ là góc giữa phương phân cực của ánh sáng tới và trục của bộ phân tích (cụm từ "angle of between light and polarizing axis" trên slide có nghĩa như vậy). Vậy $I_2=\tfrac12I_0\cos^2\phi$; với hai kính lọc **bắt chéo** ($\phi=90^\circ$) không có ánh sáng đi qua. Định luật Malus chỉ áp dụng cho ánh sáng đã phân cực.""", 3,
  why=(r"""Malus's law is in almost every final exam (chains of two or three polarizers). Typical mistakes: $\cos\phi$ instead of $\cos^2\phi$, forgetting the $\tfrac12$ of the first filter, and using the angle to the vertical instead of the angle between successive axes.""",
       r"""Định luật Malus có trong hầu hết các đề thi cuối kỳ (chuỗi hai hoặc ba bộ phân cực). Lỗi hay gặp: dùng $\cos\phi$ thay vì $\cos^2\phi$, quên hệ số $\tfrac12$ của kính lọc thứ nhất, và dùng góc so với phương thẳng đứng thay vì góc giữa hai trục liên tiếp."""),
  ex=[E(r"""Linearly polarized light of intensity $12.0$ W/m$^2$ falls on an ideal analyzer whose axis makes $35.0^\circ$ with the polarization direction. What intensity is transmitted?""",
        r"""Ánh sáng phân cực thẳng cường độ $12.0$ W/m$^2$ chiếu tới một bộ phân tích lý tưởng có trục hợp với phương phân cực góc $35.0^\circ$. Cường độ truyền qua là bao nhiêu?""",
        r"""$I=8.05$ W/m$^2$""",
        r"""The light is already polarized, so no factor $\tfrac12$: $I=I_{\max}\cos^2\phi=12.0\times\cos^235.0^\circ=12.0\times0.671=8.05$ W/m$^2$.""",
        r"""Ánh sáng đã phân cực nên không có hệ số $\tfrac12$: $I=I_{\max}\cos^2\phi=12.0\times\cos^235.0^\circ=12.0\times0.671=8.05$ W/m$^2$.""",
        chk="rel(12*cos(35*pi/180)**2, 8.05, 2e-3)"),
      E(r"""(Beyond the slides; tutorial list 33.31.) Unpolarized light in air hits a flat glass surface at $56.0^\circ$ from the normal, and the reflected light is found to be completely linearly polarized. Use Brewster's law $\tan\theta_p=n_b/n_a$ to find (a) the index of the glass, (b) the angle of refraction.""",
        r"""(Ngoài slide; danh sách bài tập 33.31.) Ánh sáng không phân cực trong không khí chiếu tới mặt thủy tinh phẳng với góc $56.0^\circ$ so với pháp tuyến, và ánh sáng phản xạ bị phân cực thẳng hoàn toàn. Dùng định luật Brewster $\tan\theta_p=n_b/n_a$ để tìm (a) chiết suất của thủy tinh, (b) góc khúc xạ.""",
        r"""(a) $n=1.48$; (b) $34.0^\circ$""",
        r"""(a) $56.0^\circ$ is the polarizing (Brewster) angle: $n=\tan56.0^\circ=1.48$. (b) At Brewster's angle the reflected and refracted rays are perpendicular, so $\theta_b=90^\circ-56.0^\circ=34.0^\circ$. Check with Snell: $\sin\theta_b=\dfrac{\sin56.0^\circ}{1.483}=0.559$, $\theta_b=34.0^\circ$.""",
        r"""(a) $56.0^\circ$ là góc phân cực (góc Brewster): $n=\tan56.0^\circ=1.48$. (b) Tại góc Brewster tia phản xạ và tia khúc xạ vuông góc với nhau, nên $\theta_b=90^\circ-56.0^\circ=34.0^\circ$. Kiểm tra bằng Snell: $\sin\theta_b=\dfrac{\sin56.0^\circ}{1.483}=0.559$, $\theta_b=34.0^\circ$.""",
        chk=["rel(tan(56*pi/180), 1.48, 2e-3)", "close(asin(sin(56*pi/180)/tan(56*pi/180))*180/pi, 34, 1e-6)"])]),

S(35, ("Quick test: three polarizers", "Câu hỏi nhanh: ba bộ phân cực"),
  r"""Unpolarized $I_0$ meets three ideal filters: axis vertical, then $60^\circ$ from the vertical, then $90^\circ$ from the vertical. Solve step by step, as on the slide:
- point A: the first filter halves unpolarized light, $I_A=\tfrac12I_0$, polarized vertically;
- point B: Malus with $60^\circ$ between the first two axes, $I_B=I_A\cos^260^\circ=\tfrac12I_0\times\tfrac14=\tfrac18I_0=0.125\,I_0$;
- point C: the angle between the second and third axes is $90^\circ-60^\circ=30^\circ$, so $I_C=I_B\cos^230^\circ=\tfrac18I_0\times\tfrac34=\tfrac{3}{32}I_0\approx0.094\,I_0$.

The trap is the last step: use the angle between **successive** axes ($30^\circ$), not the $90^\circ$ measured from the vertical.""",
  r"""Ánh sáng không phân cực $I_0$ gặp ba kính lọc lý tưởng: trục thẳng đứng, rồi lệch $60^\circ$ so với phương thẳng đứng, rồi lệch $90^\circ$ so với phương thẳng đứng. Giải từng bước, như trên slide:
- điểm A: kính lọc thứ nhất làm giảm một nửa ánh sáng không phân cực, $I_A=\tfrac12I_0$, phân cực thẳng đứng;
- điểm B: Malus với góc $60^\circ$ giữa hai trục đầu, $I_B=I_A\cos^260^\circ=\tfrac12I_0\times\tfrac14=\tfrac18I_0=0.125\,I_0$;
- điểm C: góc giữa trục thứ hai và thứ ba là $90^\circ-60^\circ=30^\circ$, nên $I_C=I_B\cos^230^\circ=\tfrac18I_0\times\tfrac34=\tfrac{3}{32}I_0\approx0.094\,I_0$.

Cái bẫy là bước cuối: dùng góc giữa hai trục **liên tiếp** ($30^\circ$), không phải góc $90^\circ$ đo từ phương thẳng đứng.""", 3,
  ex=[E(r"""Repeat the quick test with the middle filter at $20.0^\circ$ from the vertical (first axis vertical, last axis horizontal). Find $I_B$ and $I_C$ in terms of $I_0$.""",
        r"""Làm lại câu hỏi nhanh với kính lọc giữa lệch $20.0^\circ$ so với phương thẳng đứng (trục đầu thẳng đứng, trục cuối nằm ngang). Tìm $I_B$ và $I_C$ theo $I_0$.""",
        r"""$I_B=0.442\,I_0$, $I_C=0.0516\,I_0$""",
        r"""$I_A=\tfrac12I_0$. $I_B=\tfrac12I_0\cos^220.0^\circ=0.5\times0.883\,I_0=0.442\,I_0$. The angle between the middle and last axes is $90^\circ-20^\circ=70^\circ$: $I_C=0.442\,I_0\times\cos^270.0^\circ=0.442\times0.117\,I_0=0.0516\,I_0$. Compare with $0.094\,I_0$ for $60^\circ$: the output is largest when the middle axis is at $45^\circ$ (exercise of the next slide).""",
        r"""$I_A=\tfrac12I_0$. $I_B=\tfrac12I_0\cos^220.0^\circ=0.5\times0.883\,I_0=0.442\,I_0$. Góc giữa trục giữa và trục cuối là $90^\circ-20^\circ=70^\circ$: $I_C=0.442\,I_0\times\cos^270.0^\circ=0.442\times0.117\,I_0=0.0516\,I_0$. So với $0.094\,I_0$ khi góc là $60^\circ$: cường độ ra lớn nhất khi trục giữa lệch $45^\circ$ (bài tập của slide sau).""",
        chk=["rel(cos(20*pi/180)**2/2, 0.442, 2e-3)", "rel(cos(20*pi/180)**2*cos(70*pi/180)**2/2, 0.0516, 2e-3)"])]),

S(36, ("Quick test: remove the middle filter", "Câu hỏi nhanh: bỏ kính lọc ở giữa"),
  r"""Without the middle filter, the light after the first filter ($\tfrac12I_0$, vertical) meets the last filter at $90^\circ$: $I_C=\tfrac12I_0\cos^290^\circ=0$. Crossed polarizers block everything. The surprise: **adding** a filter between two crossed filters lets light through ($\tfrac{3}{32}I_0$ on the previous slide), because each filter projects the field onto a new direction, so the field is turned step by step instead of being blocked.""",
  r"""Không có kính lọc giữa, ánh sáng sau kính lọc thứ nhất ($\tfrac12I_0$, thẳng đứng) gặp kính lọc cuối ở góc $90^\circ$: $I_C=\tfrac12I_0\cos^290^\circ=0$. Hai bộ phân cực bắt chéo chặn hết ánh sáng. Điều bất ngờ: **thêm** một kính lọc vào giữa hai kính bắt chéo lại cho ánh sáng đi qua ($\tfrac{3}{32}I_0$ ở slide trước), vì mỗi kính lọc chiếu điện trường lên một phương mới, nên điện trường được xoay từng bước thay vì bị chặn.""", 3,
  ex=[E(r"""Two crossed ideal polarizers are placed in unpolarized light of intensity $I_0$. A third polarizer is inserted between them with its axis at $45^\circ$ to both. What intensity now emerges?""",
        r"""Hai bộ phân cực lý tưởng bắt chéo được đặt trong chùm ánh sáng không phân cực cường độ $I_0$. Người ta chèn một bộ phân cực thứ ba vào giữa, có trục lệch $45^\circ$ so với cả hai. Cường độ ló ra bây giờ là bao nhiêu?""",
        r"""$I=\tfrac18I_0$""",
        r"""$\tfrac12I_0$ after the first; $\tfrac12I_0\cos^245^\circ=\tfrac14I_0$ after the middle one; $\tfrac14I_0\cos^245^\circ=\tfrac18I_0$ after the last one. Without the middle filter the answer would be 0.""",
        r"""$\tfrac12I_0$ sau bộ thứ nhất; $\tfrac12I_0\cos^245^\circ=\tfrac14I_0$ sau bộ ở giữa; $\tfrac14I_0\cos^245^\circ=\tfrac18I_0$ sau bộ cuối. Nếu không có bộ ở giữa, đáp số sẽ là 0.""",
        chk="same(Rational(1,2)*cos(pi/4)**2*cos(pi/4)**2, Rational(1,8))")]),

S(37, ("Quick test: choose $\\phi$ to get $I_0/10$", "Câu hỏi nhanh: chọn $\\phi$ để được $I_0/10$"),
  r"""We want the intensity at $P$ to be $I_0/10$ with unpolarized incident light and two filters at angle $\phi$. Step 1: $I_A=\tfrac12I_0$. Step 2: Malus, $I_P=I_A\cos^2\phi$, so $\tfrac{I_0}{10}=\tfrac{I_0}{2}\cos^2\phi$ and $\cos^2\phi=\tfrac15$, as written on the slide. Step 3: $\cos\phi=\tfrac{1}{\sqrt5}=0.447$, so $\phi=63.4^\circ$. Remind students to take the square root before the inverse cosine.""",
  r"""Ta muốn cường độ tại $P$ bằng $I_0/10$ với ánh sáng tới không phân cực và hai kính lọc lệch nhau góc $\phi$. Bước 1: $I_A=\tfrac12I_0$. Bước 2: Malus, $I_P=I_A\cos^2\phi$, nên $\tfrac{I_0}{10}=\tfrac{I_0}{2}\cos^2\phi$ và $\cos^2\phi=\tfrac15$, như viết trên slide. Bước 3: $\cos\phi=\tfrac{1}{\sqrt5}=0.447$, nên $\phi=63.4^\circ$. Nhắc sinh viên lấy căn bậc hai trước khi lấy arccos.""", 3,
  ex=[E(r"""Same set-up: find $\phi$ so that the intensity at $P$ is $I_0/5$.""",
        r"""Cùng bố trí: tìm $\phi$ để cường độ tại $P$ bằng $I_0/5$.""",
        r"""$\phi=50.8^\circ$""",
        r"""$\tfrac{I_0}{5}=\tfrac{I_0}{2}\cos^2\phi$, so $\cos^2\phi=0.400$, $\cos\phi=0.632$, $\phi=50.8^\circ$. (The other solution $180^\circ-50.8^\circ$ describes the same axis.)""",
        r"""$\tfrac{I_0}{5}=\tfrac{I_0}{2}\cos^2\phi$, nên $\cos^2\phi=0.400$, $\cos\phi=0.632$, $\phi=50.8^\circ$. (Nghiệm kia $180^\circ-50.8^\circ$ ứng với cùng một trục.)""",
        chk="rel(acos(sqrt(0.4))*180/pi, 50.8, 2e-3)")]),

S(38, ("Practice: two perpendicular mirrors", "Luyện tập: hai gương vuông góc"),
  r"""Young and Freedman 33.1 (HW). The first mirror is horizontal, the second vertical, meeting at a corner. The beam hits the first mirror 11.5 cm from the corner and, after reflection, must hit the midpoint of the 28.0 cm mirror, i.e. 14.0 cm below the corner. So the reflected ray goes 11.5 cm across while it goes 14.0 cm down. The normal to the first mirror is vertical, so the angle of reflection satisfies $\tan\theta_r=\dfrac{11.5}{14.0}=0.821$, $\theta_r=39.4^\circ$, and by the law of reflection the angle of incidence is also $\theta_a=39.4^\circ$. Bonus (Young and Freedman Example 33.3): after reflecting on both perpendicular mirrors the ray leaves antiparallel to its original direction.""",
  r"""Young và Freedman 33.1 (HW, bài về nhà). Gương thứ nhất nằm ngang, gương thứ hai thẳng đứng, gặp nhau ở một góc. Chùm sáng tới gương thứ nhất cách góc 11.5 cm và sau khi phản xạ phải tới trung điểm của gương dài 28.0 cm, tức là cách góc 14.0 cm về phía dưới. Vậy tia phản xạ đi ngang 11.5 cm trong khi đi xuống 14.0 cm. Pháp tuyến của gương thứ nhất thẳng đứng, nên góc phản xạ thỏa mãn $\tan\theta_r=\dfrac{11.5}{14.0}=0.821$, $\theta_r=39.4^\circ$, và theo định luật phản xạ góc tới cũng là $\theta_a=39.4^\circ$. Thêm (Ví dụ 33.3 sách Young và Freedman): sau khi phản xạ trên cả hai gương vuông góc, tia ló ra song song ngược chiều với hướng ban đầu.""", 3,
  why=(r"""A pure geometry problem: draw the normal, mark the right triangle, and remember that the angle is measured from the normal.""",
       r"""Một bài hình học thuần túy: vẽ pháp tuyến, đánh dấu tam giác vuông, và nhớ rằng góc đo từ pháp tuyến."""),
  ex=[E(r"""Same two perpendicular mirrors, but the beam hits the first mirror 10.0 cm from the corner and the second mirror is 30.0 cm long. What angle of incidence makes the reflected ray hit the midpoint of the second mirror?""",
        r"""Cùng hai gương vuông góc, nhưng chùm sáng tới gương thứ nhất cách góc 10.0 cm và gương thứ hai dài 30.0 cm. Góc tới bằng bao nhiêu để tia phản xạ tới trung điểm của gương thứ hai?""",
        r"""$\theta_a=33.7^\circ$""",
        r"""The midpoint is 15.0 cm from the corner. $\tan\theta_r=\dfrac{10.0}{15.0}=0.667$, $\theta_r=33.7^\circ=\theta_a$.""",
        r"""Trung điểm cách góc 15.0 cm. $\tan\theta_r=\dfrac{10.0}{15.0}=0.667$, $\theta_r=33.7^\circ=\theta_a$.""",
        chk="rel(atan(10/15.0)*180/pi, 33.7, 2e-3)")]),

S(39, ("Practice: light inside the eye", "Luyện tập: ánh sáng trong mắt"),
  r"""Young and Freedman 33.2 (HW). The vitreous humor has $n=1.34$; visible light runs from 380 nm (violet) to 750 nm (red) in air.
- (1) Wavelength: $\lambda=\lambda_0/n$, from $380/1.34=284$ nm to $750/1.34=560$ nm.
- (2) Frequency: unchanged, $f=c/\lambda_0$, from $\dfrac{3.00\times10^8}{380\times10^{-9}}=7.89\times10^{14}$ Hz (violet) to $\dfrac{3.00\times10^8}{750\times10^{-9}}=4.00\times10^{14}$ Hz (red).
- (3) Speed: $v=c/n=\dfrac{3.00\times10^8}{1.34}=2.24\times10^8$ m/s for all colours (we ignore dispersion).

The colour we perceive is fixed by the frequency, which is why "red" stays red inside the eye even though its wavelength there is only 560 nm.""",
  r"""Young và Freedman 33.2 (HW, bài về nhà). Dịch kính (thể kính) có $n=1.34$; ánh sáng khả kiến trải từ 380 nm (tím) đến 750 nm (đỏ) trong không khí.
- (1) Bước sóng: $\lambda=\lambda_0/n$, từ $380/1.34=284$ nm đến $750/1.34=560$ nm.
- (2) Tần số: không đổi, $f=c/\lambda_0$, từ $\dfrac{3.00\times10^8}{380\times10^{-9}}=7.89\times10^{14}$ Hz (tím) đến $\dfrac{3.00\times10^8}{750\times10^{-9}}=4.00\times10^{14}$ Hz (đỏ).
- (3) Tốc độ: $v=c/n=\dfrac{3.00\times10^8}{1.34}=2.24\times10^8$ m/s cho mọi màu (bỏ qua tán sắc).

Màu ta cảm nhận được xác định bởi tần số, vì vậy ánh sáng "đỏ" vẫn đỏ bên trong mắt dù bước sóng của nó ở đó chỉ còn 560 nm.""", 3,
  ex=[E(r"""Light of vacuum wavelength 500 nm enters the cornea ($n=1.376$). Find its wavelength, frequency and speed in the cornea.""",
        r"""Ánh sáng có bước sóng trong chân không 500 nm đi vào giác mạc ($n=1.376$). Tìm bước sóng, tần số và tốc độ của nó trong giác mạc.""",
        r"""$\lambda=363$ nm, $f=6.00\times10^{14}$ Hz, $v=2.18\times10^8$ m/s""",
        r"""$\lambda=\dfrac{500}{1.376}=363$ nm; $f=\dfrac{3.00\times10^8}{500\times10^{-9}}=6.00\times10^{14}$ Hz (same as in air); $v=\dfrac{3.00\times10^8}{1.376}=2.18\times10^8$ m/s.""",
        r"""$\lambda=\dfrac{500}{1.376}=363$ nm; $f=\dfrac{3.00\times10^8}{500\times10^{-9}}=6.00\times10^{14}$ Hz (như trong không khí); $v=\dfrac{3.00\times10^8}{1.376}=2.18\times10^8$ m/s.""",
        chk=["rel(500/1.376, 363, 2e-3)", "rel(3e8/500e-9, 6.00e14, 1e-3)", "rel(3e8/1.376, 2.18e8, 2e-3)"])]),

S(40, ("Practice: water over a slab of material $X$", "Luyện tập: lớp nước trên tấm chất $X$"),
  r"""Young and Freedman 33.11 (HW). Read the figure carefully: the $48^\circ$ in the water is measured from the normal, but the $65^\circ$ in $X$ is measured from the **interface**, so the angle with the normal in $X$ is $90^\circ-65^\circ=25^\circ$.
- (1) Snell at the $X$–water interface: $n_X\sin25^\circ=1.33\sin48^\circ$, so $n_X=\dfrac{1.33\times0.743}{0.423}=2.34$.
- (2) Snell at the water–air surface: $1.33\sin48^\circ=1.00\sin\theta_{\text{air}}$, $\sin\theta_{\text{air}}=0.988$, $\theta_{\text{air}}=81.3^\circ$.

Remark: for parallel layers $n\sin\theta$ is the same in every layer, so $\theta_{\text{air}}$ could be found directly from $n_X\sin25^\circ$.""",
  r"""Young và Freedman 33.11 (HW, bài về nhà). Đọc hình cẩn thận: góc $48^\circ$ trong nước đo từ pháp tuyến, nhưng góc $65^\circ$ trong $X$ đo từ **mặt phân cách**, nên góc với pháp tuyến trong $X$ là $90^\circ-65^\circ=25^\circ$.
- (1) Snell tại mặt phân cách $X$–nước: $n_X\sin25^\circ=1.33\sin48^\circ$, nên $n_X=\dfrac{1.33\times0.743}{0.423}=2.34$.
- (2) Snell tại mặt nước–không khí: $1.33\sin48^\circ=1.00\sin\theta_{\text{kk}}$, $\sin\theta_{\text{kk}}=0.988$, $\theta_{\text{kk}}=81.3^\circ$.

Nhận xét: với các lớp song song, $n\sin\theta$ như nhau trong mọi lớp, nên có thể tìm $\theta_{\text{kk}}$ trực tiếp từ $n_X\sin25^\circ$.""", 3,
  why=(r"""Exam figures often give an angle from the surface; converting to the angle from the normal is the first step.""",
       r"""Hình trong đề thi thường cho góc đo từ bề mặt; đổi sang góc đo từ pháp tuyến là bước đầu tiên."""),
  ex=[E(r"""Same beaker, new figure: in $X$ the ray makes $70.0^\circ$ with the interface, and in the water it makes $40.0^\circ$ with the normal ($n_{\text{water}}=1.33$). Find $n_X$ and the angle with the normal in the air.""",
        r"""Cùng cốc, hình mới: trong $X$ tia hợp với mặt phân cách góc $70.0^\circ$, và trong nước tia hợp với pháp tuyến góc $40.0^\circ$ ($n_{\text{nước}}=1.33$). Tìm $n_X$ và góc với pháp tuyến trong không khí.""",
        r"""$n_X=2.50$, $\theta_{\text{air}}=58.7^\circ$""",
        r"""Angle with the normal in $X$: $90^\circ-70.0^\circ=20.0^\circ$. $n_X=\dfrac{1.33\sin40.0^\circ}{\sin20.0^\circ}=\dfrac{0.855}{0.342}=2.50$. Air: $\sin\theta=1.33\sin40.0^\circ=0.855$, $\theta=58.7^\circ$.""",
        r"""Góc với pháp tuyến trong $X$: $90^\circ-70.0^\circ=20.0^\circ$. $n_X=\dfrac{1.33\sin40.0^\circ}{\sin20.0^\circ}=\dfrac{0.855}{0.342}=2.50$. Không khí: $\sin\theta=1.33\sin40.0^\circ=0.855$, $\theta=58.7^\circ$.""",
        chk=["rel(1.33*sin(40*pi/180)/sin(20*pi/180), 2.50, 2e-3)", "rel(asin(1.33*sin(40*pi/180))*180/pi, 58.7, 2e-3)"])]),

S(41, ("Practice: the light pipe", "Luyện tập: ống dẫn sáng"),
  r"""Young and Freedman 33.15 (HW). Note: the text asks for $\theta$ but the figure labels the same angle $\beta$, the angle between the face $AB$ and the horizontal light ray. The angle of incidence on $AB$ (from the normal) is $90^\circ-\beta$. All the light is reflected if $90^\circ-\beta\ge\theta_{\text{crit}}$, so $\beta_{\max}=90^\circ-\theta_{\text{crit}}$.
- (1) In air: $\theta_{\text{crit}}=\sin^{-1}(1/1.60)=38.7^\circ$, so $\beta_{\max}=51.3^\circ$.
- (2) In water: $\theta_{\text{crit}}=\sin^{-1}(1.33/1.60)=56.2^\circ$, so $\beta_{\max}=33.8^\circ$.

In water the critical angle is larger, so the face must be cut at a smaller angle.""",
  r"""Young và Freedman 33.15 (HW, bài về nhà). Lưu ý: đề bài hỏi $\theta$ nhưng hình ghi cùng góc đó là $\beta$, góc giữa mặt $AB$ và tia sáng nằm ngang. Góc tới trên $AB$ (đo từ pháp tuyến) là $90^\circ-\beta$. Toàn bộ ánh sáng bị phản xạ nếu $90^\circ-\beta\ge\theta_{\text{crit}}$, nên $\beta_{\max}=90^\circ-\theta_{\text{crit}}$.
- (1) Trong không khí: $\theta_{\text{crit}}=\sin^{-1}(1/1.60)=38.7^\circ$, nên $\beta_{\max}=51.3^\circ$.
- (2) Trong nước: $\theta_{\text{crit}}=\sin^{-1}(1.33/1.60)=56.2^\circ$, nên $\beta_{\max}=33.8^\circ$.

Trong nước góc tới hạn lớn hơn, nên phải cắt mặt với góc nhỏ hơn.""", 3,
  ex=[E(r"""Repeat the light-pipe problem for a plastic of index 1.50: largest $\beta$ (a) in air, (b) in water ($n=1.33$).""",
        r"""Làm lại bài ống dẫn sáng với nhựa chiết suất 1.50: $\beta$ lớn nhất (a) trong không khí, (b) trong nước ($n=1.33$).""",
        r"""(a) $48.2^\circ$; (b) $27.5^\circ$""",
        r"""(a) $\theta_{\text{crit}}=\sin^{-1}(1/1.50)=41.8^\circ$, $\beta_{\max}=90^\circ-41.8^\circ=48.2^\circ$. (b) $\theta_{\text{crit}}=\sin^{-1}(1.33/1.50)=62.5^\circ$, $\beta_{\max}=27.5^\circ$.""",
        r"""(a) $\theta_{\text{crit}}=\sin^{-1}(1/1.50)=41.8^\circ$, $\beta_{\max}=90^\circ-41.8^\circ=48.2^\circ$. (b) $\theta_{\text{crit}}=\sin^{-1}(1.33/1.50)=62.5^\circ$, $\beta_{\max}=27.5^\circ$.""",
        chk=["rel(90 - asin(1/1.50)*180/pi, 48.2, 2e-3)", "rel(90 - asin(1.33/1.50)*180/pi, 27.5, 2e-3)"])]),

S(42, ("Practice: critical angle at a liquid–air interface", "Luyện tập: góc tới hạn tại mặt chất lỏng–không khí"),
  r"""Young and Freedman 33.17. First find the index of the liquid from the critical angle: $\sin42.5^\circ=\dfrac{1.00}{n}$, so $n=1.48$.
- (1) Light in the liquid at $35^\circ$ (smaller than $42.5^\circ$, so it does get out): $\sin\theta_{\text{air}}=1.48\sin35^\circ=0.849$, $\theta_{\text{air}}=58.1^\circ$.
- (2) Light in air at $35^\circ$: $\sin\theta_{\text{liq}}=\dfrac{\sin35^\circ}{1.48}=0.388$, $\theta_{\text{liq}}=22.8^\circ$.

The two answers differ although the angle of incidence is the same: the direction of travel decides which index goes with which angle.""",
  r"""Young và Freedman 33.17. Trước hết tìm chiết suất chất lỏng từ góc tới hạn: $\sin42.5^\circ=\dfrac{1.00}{n}$, nên $n=1.48$.
- (1) Ánh sáng trong chất lỏng tới với góc $35^\circ$ (nhỏ hơn $42.5^\circ$, nên nó ló ra được): $\sin\theta_{\text{kk}}=1.48\sin35^\circ=0.849$, $\theta_{\text{kk}}=58.1^\circ$.
- (2) Ánh sáng trong không khí tới với góc $35^\circ$: $\sin\theta_{\text{lỏng}}=\dfrac{\sin35^\circ}{1.48}=0.388$, $\theta_{\text{lỏng}}=22.8^\circ$.

Hai đáp số khác nhau dù góc tới như nhau: chiều truyền quyết định chiết suất nào đi với góc nào.""", 3,
  ex=[E(r"""The critical angle at a liquid–air interface is $48.0^\circ$. (a) Find the index of the liquid. (b) A ray in the liquid hits the surface at $30.0^\circ$: find the angle of refraction in air. (c) A ray in air hits the surface at $30.0^\circ$: find the angle of refraction in the liquid.""",
        r"""Góc tới hạn tại mặt chất lỏng–không khí là $48.0^\circ$. (a) Tìm chiết suất chất lỏng. (b) Một tia trong chất lỏng tới mặt với góc $30.0^\circ$: tìm góc khúc xạ trong không khí. (c) Một tia trong không khí tới mặt với góc $30.0^\circ$: tìm góc khúc xạ trong chất lỏng.""",
        r"""(a) $n=1.35$; (b) $42.3^\circ$; (c) $21.8^\circ$""",
        r"""(a) $n=\dfrac{1}{\sin48.0^\circ}=1.35$. (b) $\sin\theta=n\sin30.0^\circ=\dfrac{0.500}{\sin48.0^\circ}=0.673$, $\theta=42.3^\circ$. (c) $\sin\theta=\dfrac{\sin30.0^\circ}{n}=0.500\sin48.0^\circ=0.372$, $\theta=21.8^\circ$.""",
        r"""(a) $n=\dfrac{1}{\sin48.0^\circ}=1.35$. (b) $\sin\theta=n\sin30.0^\circ=\dfrac{0.500}{\sin48.0^\circ}=0.673$, $\theta=42.3^\circ$. (c) $\sin\theta=\dfrac{\sin30.0^\circ}{n}=0.500\sin48.0^\circ=0.372$, $\theta=21.8^\circ$.""",
        chk=["rel(1/sin(48*pi/180), 1.35, 5e-3)", "rel(asin(sin(30*pi/180)/sin(48*pi/180))*180/pi, 42.3, 2e-3)",
             "rel(asin(sin(30*pi/180)*sin(48*pi/180))*180/pi, 21.8, 2e-3)"])]),

S(43, ("Thank you", "Cảm ơn"),
  r"""End of the lecture. Summary in two formulas: Snell's law $n_a\sin\theta_a=n_b\sin\theta_b$ (with total internal reflection when $\sin\theta_a\ge n_b/n_a$) and Malus's law $I=I_{\max}\cos^2\phi$. Next lecture, chapter 34: images formed by mirrors and lenses.""",
  r"""Kết thúc bài giảng. Tóm tắt bằng hai công thức: định luật Snell $n_a\sin\theta_a=n_b\sin\theta_b$ (với phản xạ toàn phần khi $\sin\theta_a\ge n_b/n_a$) và định luật Malus $I=I_{\max}\cos^2\phi$. Bài sau, chương 34: ảnh tạo bởi gương và thấu kính.""", 1),
]
