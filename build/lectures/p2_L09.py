# -*- coding: utf-8 -*-
"""Physics II, Lecture L09 (Optics deck 2, slides 1-34 of 34): Geometric optics (Dr. Le Thi Ly).
Plane mirrors and plane refracting surfaces, sign rules, lateral magnification, spherical mirrors, refraction at a spherical
surface, thin lenses, the lensmaker's equation, principal-ray diagrams and a two-lens system. Sign convention: Young and Freedman."""
from lec_lib import S, E

LECTURE = dict(id="L09", pages=34,
    title=("Geometric optics: mirrors, refracting surfaces and thin lenses", "Quang hình học: gương, mặt khúc xạ và thấu kính mỏng"),
    chapter="Chapter 9 · Geometric optics (slides 1–34 of 34) · Chương 9 · Quang hình học (slide 1–34 trên 34)",
    books="Young and Freedman ch. 34 · Halliday ch. 34",
    intro=(r"""This lecture builds images with rays. Slides 1–3 are the title, the course table and the outline. Part 1, slides 4–9: **reflection and refraction at a plane surface** (definitions, the plane mirror, the plane refracting surface, the **sign rules**, lateral magnification, two mirrors). Part 2, slides 10–15: **spherical mirrors** (the mirror equation $\frac1s+\frac1{s'}=\frac1f$ with $f=R/2$, concave and convex mirrors, the four principal rays). Part 3, slides 16–21: **refraction at a spherical surface** ($\frac{n_a}{s}+\frac{n_b}{s'}=\frac{n_b-n_a}{R}$, the glass-rod examples, apparent depth). Part 4, slides 22–34: **thin lenses** (converging and diverging lenses, the lensmaker's equation, ray diagrams, worked examples and an image of an image).

**Sign convention.** The whole deck uses the convention of Young and Freedman, and so does this script: $s>0$ when the object is on the side of the **incoming** light; $s'>0$ when the image is on the side of the **outgoing** light; $R>0$ when the centre of curvature is on the side of the **outgoing** light. Then $f>0$ for a concave mirror and a converging lens, $f<0$ for a convex mirror and a diverging lens; $s'<0$ means a virtual image; $m<0$ means an inverted image. Halliday writes $p,i,r$ for $s,s',R$ and gets the same signs. Mixing two conventions in one problem is the number one source of lost marks.

Plan: spend real time on slide 7 (sign rules) and make the students state the sign of every quantity before they calculate. Then the three object–image formulas (mirror, refracting surface, thin lens) are one idea used three times. Finish with the worked examples of slides 32–34, which are the exam format. Note two slide errors on the way: real and virtual image are swapped on slide 4, and the index inequality is reversed in the text of slide 6.""",
           r"""Bài này dựng ảnh bằng tia sáng. Slide 1–3 là trang bìa, bảng chương trình và dàn ý. Phần 1, slide 4–9: **phản xạ và khúc xạ ở mặt phẳng** (định nghĩa, gương phẳng, mặt khúc xạ phẳng, **quy tắc dấu**, độ phóng đại ngang, hai gương). Phần 2, slide 10–15: **gương cầu** (phương trình gương $\frac1s+\frac1{s'}=\frac1f$ với $f=R/2$, gương cầu lõm và lồi, bốn tia chính). Phần 3, slide 16–21: **khúc xạ ở mặt cầu** ($\frac{n_a}{s}+\frac{n_b}{s'}=\frac{n_b-n_a}{R}$, các ví dụ thanh thủy tinh, độ sâu biểu kiến). Phần 4, slide 22–34: **thấu kính mỏng** (thấu kính hội tụ và phân kỳ, công thức thợ làm kính, vẽ đường đi tia sáng, các ví dụ giải sẵn và ảnh của một ảnh).

**Quy ước dấu.** Cả bộ slide dùng quy ước của Young và Freedman, và kịch bản này cũng vậy: $s>0$ khi vật ở cùng phía với ánh sáng **tới**; $s'>0$ khi ảnh ở cùng phía với ánh sáng **ló ra**; $R>0$ khi tâm cong ở cùng phía với ánh sáng **ló ra**. Khi đó $f>0$ với gương cầu lõm và thấu kính hội tụ, $f<0$ với gương cầu lồi và thấu kính phân kỳ; $s'<0$ nghĩa là ảnh ảo; $m<0$ nghĩa là ảnh ngược chiều. Halliday viết $p,i,r$ thay cho $s,s',R$ và cho cùng các dấu. Trộn hai quy ước trong một bài là nguyên nhân mất điểm số một.

Kế hoạch: dành thời gian thật sự cho slide 7 (quy tắc dấu) và yêu cầu bạn nêu dấu của từng đại lượng trước khi tính. Khi đó ba công thức liên hệ vật – ảnh (gương, mặt khúc xạ, thấu kính mỏng) chỉ là một ý tưởng dùng ba lần. Kết thúc bằng các ví dụ ở slide 32–34, đúng dạng đề thi. Lưu ý hai lỗi trên slide: định nghĩa ảnh thật và ảnh ảo bị đảo ở slide 4, và bất đẳng thức chiết suất bị viết ngược trong phần chữ của slide 6."""))

SLIDES = [
S(1, ("Title: Geometric optics", "Trang bìa: Quang hình học"),
  r"""Title slide of the second optics lecture, Geometric Optics, by Dr. Lê Thị Lý. The photo shows engineers in a clean room and their reflection in a large polished mirror: the instruments of astronomy are built on the simple ray rules of today.""",
  r"""Trang bìa bài quang học thứ hai, Quang hình học, của TS. Lê Thị Lý. Bức ảnh cho thấy các kỹ sư trong phòng sạch và ảnh của họ trong một tấm gương lớn được đánh bóng: các dụng cụ thiên văn được chế tạo dựa trên những quy tắc tia sáng đơn giản của hôm nay.""", 1),

S(2, ("Course overview and assessment", "Tổng quan môn học và đánh giá"),
  r"""The table of the optics part: geometric optics is its chapter 2 (module 9 on this site), with 5.0 hours of lecture and 2.0 hours of exercises, the largest block. Assessment: attendance 10%, midterm 30%, final exam 60%; geometric optics is examined in the final. The textbook is Young and Freedman, University Physics, 15th edition (the slide misspells the first author's name, Hugh D. Young).""",
  r"""Bảng chương trình phần quang học: quang hình học là chương 2 của phần này (module 9 trên trang web), gồm 5,0 giờ lý thuyết và 2,0 giờ bài tập, khối lớn nhất. Đánh giá: chuyên cần 10%, giữa kỳ 30%, cuối kỳ 60%; quang hình học được kiểm tra trong bài thi cuối kỳ. Giáo trình là Young và Freedman, University Physics, ấn bản 15 (slide viết sai tên tác giả đầu, đúng là Hugh D. Young).""", 1),

S(3, ("Outline and learning outcomes", "Dàn ý và chuẩn đầu ra"),
  r"""Four parts: reflection and refraction at a plane surface, reflection at a spherical surface, refraction at a spherical surface, thin lenses. By the end the student should explain how a plane mirror forms an image, why concave and convex mirrors give different kinds of images, how a curved interface between two transparent media forms an image, and what in a lens decides the type of image.""",
  r"""Bốn phần: phản xạ và khúc xạ ở mặt phẳng, phản xạ ở mặt cầu, khúc xạ ở mặt cầu, thấu kính mỏng. Cuối bài bạn cần giải thích được gương phẳng tạo ảnh thế nào, vì sao gương cầu lõm và lồi cho các loại ảnh khác nhau, một mặt cong ngăn cách hai môi trường trong suốt tạo ảnh ra sao, và yếu tố nào của thấu kính quyết định loại ảnh.""", 1),

S(4, ("Definitions: object, image, real and virtual", "Định nghĩa: vật, ảnh, thật và ảo"),
  r"""An **object** is anything from which rays radiate: self-luminous (a lamp, the Sun) or lit by another source. A point object has no size; an extended object has length, width and height. The **object point** is the source of the incident rays; the **image point** is the point the outgoing rays come from, or seem to come from. In the figure the rays from $P$ reflect on the plane mirror, and their backward extensions (dashed) meet at $P'$ behind the mirror.

Note: the last two lines of the slide are swapped. The correct definitions are: a **real image** is formed when the outgoing rays **really pass** through the image point (you can catch it on a screen); a **virtual image** is formed when the outgoing rays **do not** pass through it but only appear to diverge from it. The image $P'$ in the figure is virtual: no light goes behind the mirror.""",
  r"""**Vật** là bất cứ thứ gì phát ra tia sáng: tự phát sáng (bóng đèn, Mặt Trời) hoặc được chiếu sáng bởi nguồn khác. Vật điểm không có kích thước; vật có kích thước (vật mở rộng) có chiều dài, rộng và cao. **Điểm vật** là nguồn của các tia tới; **điểm ảnh** là điểm mà các tia ló đi ra từ đó, hoặc có vẻ đi ra từ đó. Trên hình, các tia từ $P$ phản xạ trên gương phẳng, và đường kéo dài ngược (nét đứt) của chúng gặp nhau tại $P'$ sau gương.

Lưu ý: hai dòng cuối của slide bị đảo. Định nghĩa đúng là: **ảnh thật** được tạo thành khi các tia ló **thật sự đi qua** điểm ảnh (có thể hứng trên màn); **ảnh ảo** được tạo thành khi các tia ló **không** đi qua điểm đó mà chỉ có vẻ phân kỳ ra từ nó. Ảnh $P'$ trên hình là ảnh ảo: không có ánh sáng nào đi ra sau gương.""", 2,
  why=(r"""Real versus virtual decides the sign of $s'$ in every later formula; the swapped definition on the slide must not be memorised.""",
       r"""Thật hay ảo quyết định dấu của $s'$ trong mọi công thức sau; không được học thuộc định nghĩa bị đảo trên slide."""),
  ex=[E(r"""A candle flame is in front of a lens and a sharp picture of the flame appears on a sheet of paper behind the lens. Is that image real or virtual? What about the face you see in a bathroom mirror?""",
        r"""Một ngọn nến đặt trước thấu kính và một hình sắc nét của ngọn lửa hiện lên trên tờ giấy phía sau thấu kính. Ảnh đó là thật hay ảo? Còn khuôn mặt bạn thấy trong gương phòng tắm thì sao?""",
        (r"""Paper: real. Bathroom mirror: virtual.""", r"""Trên giấy: ảnh thật. Gương phòng tắm: ảnh ảo."""),
        r"""The picture on paper exists because light really arrives at each image point: the image is **real**. In the bathroom mirror the reflected rays only seem to come from points behind the glass, where no light goes: the image is **virtual** and cannot be caught on a screen.""",
        r"""Hình trên tờ giấy tồn tại vì ánh sáng thật sự tới từng điểm ảnh: ảnh **thật**. Trong gương phòng tắm, các tia phản xạ chỉ có vẻ đi ra từ các điểm phía sau tấm kính, nơi không có ánh sáng tới: ảnh **ảo** và không hứng được trên màn.""",
        chk=None)]),

S(5, ("Image formation by a plane mirror", "Sự tạo ảnh bởi gương phẳng"),
  r"""Find the image of a point $P$ at object distance $s$. Use two rays. The ray $PV$ along the normal reflects straight back. The ray $PB$ makes an angle $\theta$ with $PV$ and reflects with the same angle $\theta$ to the normal (law of reflection). Extend the reflected ray backwards: it crosses the axis at $P'$.

The triangles $PVB$ and $P'VB$ share the side $VB=h$ and have the same angle $\theta$, so they are congruent: $\tan\theta=h/s=h/|s'|$, hence $|s'|=s$. The result does not depend on $\theta$: **all** rays from $P$ seem to come from the same $P'$, so a plane mirror forms a perfect point image. With the sign rules of slide 7 the image is behind the mirror, not on the outgoing side, so $s'=-s$: the image is virtual.""",
  r"""Tìm ảnh của điểm $P$ ở khoảng cách vật $s$. Dùng hai tia. Tia $PV$ theo pháp tuyến phản xạ ngược lại đúng đường cũ. Tia $PB$ hợp với $PV$ góc $\theta$ và phản xạ với cùng góc $\theta$ so với pháp tuyến (định luật phản xạ). Kéo dài tia phản xạ về phía sau: nó cắt trục tại $P'$.

Hai tam giác $PVB$ và $P'VB$ có chung cạnh $VB=h$ và cùng góc $\theta$, nên chúng bằng nhau: $\tan\theta=h/s=h/|s'|$, suy ra $|s'|=s$. Kết quả không phụ thuộc $\theta$: **mọi** tia từ $P$ đều có vẻ đi ra từ cùng một điểm $P'$, nên gương phẳng tạo ảnh điểm hoàn hảo. Theo quy tắc dấu ở slide 7, ảnh nằm sau gương, không ở phía ánh sáng ló, nên $s'=-s$: ảnh ảo.""", 3,
  why=(r"""$s'=-s$ is the simplest object–image relation; it is also the $R\to\infty$ limit of the spherical-mirror equation, a useful check.""",
       r"""$s'=-s$ là hệ thức vật – ảnh đơn giản nhất; nó cũng là giới hạn $R\to\infty$ của phương trình gương cầu, một phép kiểm tra hữu ích."""),
  ex=[E(r"""A pencil 8.0 cm long is held perpendicular to a plane mirror, with the tip of the lead 10.0 cm from the mirror and the end of the eraser 18.0 cm from it. How long is the image of the pencil, and which end of the image is closer to the mirror? (cf. Young and Freedman 34.3, numbers changed)""",
        r"""Một cây bút chì dài 8,0 cm được giữ vuông góc với một gương phẳng, đầu ngòi cách gương 10,0 cm và đầu tẩy cách gương 18,0 cm. Ảnh của bút chì dài bao nhiêu, và đầu nào của ảnh gần gương hơn? (xem Young và Freedman 34.3, đã đổi số)""",
        (r"""$8.0\ \text{cm}$; the tip of the lead""", r"""$8{,}0\ \text{cm}$; đầu ngòi chì"""),
        r"""Each point has $s'=-s$. The tip image is at $s'=-10.0$ cm (10.0 cm behind the mirror), the eraser image at $s'=-18.0$ cm. Length: $18.0-10.0=8.0$ cm, the same as the pencil. The tip image is closer to the mirror. The image points the other way along the axis: only the front–back direction is reversed (slide 8).""",
        r"""Mỗi điểm có $s'=-s$. Ảnh của đầu ngòi ở $s'=-10{,}0$ cm (sau gương 10,0 cm), ảnh của đầu tẩy ở $s'=-18{,}0$ cm. Chiều dài: $18{,}0-10{,}0=8{,}0$ cm, bằng chiều dài bút chì. Ảnh đầu ngòi gần gương hơn. Ảnh hướng theo chiều ngược lại dọc trục: chỉ chiều trước – sau bị đảo (slide 8).""",
        chk="rel(abs(-18.0 - (-10.0)), 8.0)")]),

S(6, ("Image formation by a plane refracting surface", "Sự tạo ảnh bởi mặt khúc xạ phẳng"),
  r"""Same idea with refraction. The point source $P$ is inside medium $a$; its rays reach the flat interface and refract into medium $b$ following Snell's law. Extended backwards, the refracted rays meet near $P'$: the outgoing rays only seem to come from $P'$, so the image is **virtual**.

Note: the slide title says "plane mirror (refraction)", but there is no mirror here: it is a **plane refracting surface**. Also, the box says $n_a<n_b$ while the figure shows $n_a>n_b$ (for example an object in water seen from air). The figure is the consistent one: with $n_a>n_b$ the rays bend **away** from the normal, so $P'$ is **closer** to the surface than $P$, as drawn. (With $n_a<n_b$ the image would be farther from the surface.) The exact formula is on slide 18.""",
  r"""Cùng ý tưởng với khúc xạ. Nguồn điểm $P$ nằm trong môi trường $a$; các tia của nó tới mặt phân cách phẳng và khúc xạ sang môi trường $b$ theo định luật Snell. Kéo dài ngược lại, các tia khúc xạ gặp nhau gần $P'$: các tia ló chỉ có vẻ đi ra từ $P'$, nên ảnh là **ảnh ảo**.

Lưu ý: tiêu đề slide ghi "gương phẳng (khúc xạ)", nhưng ở đây không có gương: đây là **mặt khúc xạ phẳng**. Ngoài ra, khung chữ ghi $n_a<n_b$ trong khi hình vẽ là $n_a>n_b$ (ví dụ vật trong nước nhìn từ không khí). Hình vẽ mới là nhất quán: với $n_a>n_b$ các tia bị lệch **ra xa** pháp tuyến, nên $P'$ **gần** mặt phân cách hơn $P$, đúng như hình. (Với $n_a<n_b$ ảnh sẽ ở xa mặt phân cách hơn.) Công thức chính xác ở slide 18.""", 2),

S(7, ("Sign rules", "Quy tắc dấu"),
  r"""These three rules (Young and Freedman) are used in every formula of the lecture.

- Rule 1: $s>0$ when the object is on the same side as the **incoming** light, otherwise $s<0$ (a virtual object, slide 31).
- Rule 2: $s'>0$ when the image is on the same side as the **outgoing** light, otherwise $s'<0$.
- Rule 3: $R>0$ when the centre of curvature $C$ is on the same side as the **outgoing** light, otherwise $R<0$.

Point at the figures. Reflection: the outgoing light returns to the front, so the image $P'$ behind the mirror has $s'<0$. Refraction: the outgoing light goes to the right, so $P'$ on the left (incoming side) has $s'<0$. Concave mirror: $C$ is in front, where the reflected light goes, so $R>0$; convex mirror: $C$ is behind, so $R<0$. The classic trap: for a mirror, "positive" is **in front**; for a lens or refracting surface, a positive image is **behind** it. Halliday's "real is positive, virtual is negative" gives the same signs.""",
  r"""Ba quy tắc này (Young và Freedman) được dùng trong mọi công thức của bài.

- Quy tắc 1: $s>0$ khi vật ở cùng phía với ánh sáng **tới**, ngược lại $s<0$ (vật ảo, slide 31).
- Quy tắc 2: $s'>0$ khi ảnh ở cùng phía với ánh sáng **ló ra**, ngược lại $s'<0$.
- Quy tắc 3: $R>0$ khi tâm cong $C$ ở cùng phía với ánh sáng **ló ra**, ngược lại $R<0$.

Chỉ vào các hình. Phản xạ: ánh sáng ló quay về phía trước gương, nên ảnh $P'$ sau gương có $s'<0$. Khúc xạ: ánh sáng ló đi sang phải, nên $P'$ ở bên trái (phía ánh sáng tới) có $s'<0$. Gương cầu lõm: $C$ ở phía trước, nơi ánh sáng phản xạ đi tới, nên $R>0$; gương cầu lồi: $C$ ở phía sau, nên $R<0$. Bẫy kinh điển: với gương, "dương" là **phía trước** gương; với thấu kính hoặc mặt khúc xạ, ảnh dương nằm **phía sau** nó. Quy ước "thật dương, ảo âm" của Halliday cho cùng các dấu.""", 3,
  why=(r"""Every numerical answer of this chapter depends on getting these signs right; state the sign of $s$, $s'$, $R$ (or $f$) before substituting.""",
       r"""Mọi đáp số của chương này phụ thuộc vào việc lấy đúng các dấu này; hãy nêu dấu của $s$, $s'$, $R$ (hoặc $f$) trước khi thay số."""),
  ex=[]),

S(8, ("Extended object in a plane mirror; lateral magnification", "Vật mở rộng trước gương phẳng; độ phóng đại ngang"),
  r"""The image of an extended object $PQ$ is built point by point: $P'$ from $P$, $Q'$ from $Q$. Define the **lateral magnification** $m=y'/y$ (image height over object height, with signs). $m>0$: **erect** image (same direction as the object); $m<0$: **inverted** image. For a plane mirror the two triangles in the figure are congruent, so $y'=y$ and $m=+1$: erect and the same size.

For a 3-D object the mirror reverses **only the front–back direction** (perpendicular to the mirror): up stays up, left stays left, but the image of a right hand is a left hand. The word RIGHT on the hand in the photo is read backwards in the reflection for this reason. The image is virtual, erect and reversed.""",
  r"""Ảnh của vật mở rộng $PQ$ được dựng từng điểm: $P'$ từ $P$, $Q'$ từ $Q$. Định nghĩa **độ phóng đại ngang** $m=y'/y$ (chiều cao ảnh chia chiều cao vật, có dấu). $m>0$: ảnh **cùng chiều** với vật; $m<0$: ảnh **ngược chiều**. Với gương phẳng, hai tam giác trên hình bằng nhau, nên $y'=y$ và $m=+1$: ảnh cùng chiều và cùng kích thước.

Với vật ba chiều, gương chỉ đảo **chiều trước – sau** (vuông góc với gương): trên vẫn là trên, trái vẫn là trái, nhưng ảnh của bàn tay phải là một bàn tay trái. Vì thế chữ RIGHT trên bàn tay trong ảnh chụp bị đọc ngược trong ảnh phản xạ. Ảnh là ảnh ảo, cùng chiều và bị đảo ngược trước – sau.""", 3,
  why=(r"""The sign of $m$ answers the exam question "erect or inverted?"; $|m|$ answers "enlarged or reduced?".""",
       r"""Dấu của $m$ trả lời câu hỏi thi "cùng chiều hay ngược chiều?"; $|m|$ trả lời "phóng to hay thu nhỏ?"."""),
  ex=[E(r"""A person 1.80 m tall, whose eyes are 0.10 m below the top of the head, wants to see the whole body in a vertical plane mirror. What is the minimum height of the mirror, and at what heights above the floor are its top and bottom edges?""",
        r"""Một người cao 1,80 m, mắt cách đỉnh đầu 0,10 m, muốn nhìn thấy toàn thân trong một gương phẳng thẳng đứng. Chiều cao tối thiểu của gương là bao nhiêu, và mép trên, mép dưới của gương ở độ cao nào so với sàn?""",
        (r"""$0.90\ \text{m}$; top edge at $1.75\ \text{m}$, bottom edge at $0.85\ \text{m}$""", r"""$0{,}90\ \text{m}$; mép trên ở $1{,}75\ \text{m}$, mép dưới ở $0{,}85\ \text{m}$"""),
        r"""The ray from the top of the head reaches the eye after reflecting at the point halfway in height between the head (1.80 m) and the eyes (1.70 m): top edge at $(1.80+1.70)/2=1.75$ m. The ray from the feet reflects halfway between the feet (0) and the eyes: bottom edge at $1.70/2=0.85$ m. Height of mirror: $1.75-0.85=0.90$ m, half the body height, and independent of the distance to the mirror.""",
        r"""Tia từ đỉnh đầu tới mắt sau khi phản xạ tại điểm ở chính giữa độ cao của đỉnh đầu (1,80 m) và mắt (1,70 m): mép trên ở $(1{,}80+1{,}70)/2=1{,}75$ m. Tia từ bàn chân phản xạ ở chính giữa bàn chân (0) và mắt: mép dưới ở $1{,}70/2=0{,}85$ m. Chiều cao gương: $1{,}75-0{,}85=0{,}90$ m, bằng nửa chiều cao người, và không phụ thuộc khoảng cách tới gương.""",
        chk=["rel((1.80 + 1.70)/2, 1.75)", "rel(1.70/2, 0.85)", "rel(1.75 - 0.85, 1.80/2)"])]),

S(9, ("Images formed by two plane mirrors", "Ảnh tạo bởi hai gương phẳng"),
  r"""Two mirrors at right angles. Mirror 1 forms $P_1'$, mirror 2 forms $P_2'$. Some rays reflect on mirror 1 and then on mirror 2: for mirror 2 the image $P_1'$ acts as an object, and its image is $P_3'$. The eye therefore sees three images. The rule on the slide is the key idea of the whole lecture: **an image formed by one surface can serve as the object for the next surface**. We use it again for the lensmaker's equation (slide 26) and for two lenses (slide 34). For mirrors at an angle $\theta$ with $360^\circ/\theta$ an even integer, the number of images is $360^\circ/\theta-1$ (3 for $90^\circ$).""",
  r"""Hai gương vuông góc với nhau. Gương 1 tạo ảnh $P_1'$, gương 2 tạo ảnh $P_2'$. Một số tia phản xạ trên gương 1 rồi trên gương 2: với gương 2, ảnh $P_1'$ đóng vai trò vật, và ảnh của nó là $P_3'$. Vì vậy mắt thấy ba ảnh. Quy tắc trên slide là ý tưởng then chốt của cả bài: **ảnh tạo bởi một mặt có thể làm vật cho mặt tiếp theo**. Ta dùng lại nó cho công thức thợ làm kính (slide 26) và cho hệ hai thấu kính (slide 34). Với hai gương hợp góc $\theta$ mà $360^\circ/\theta$ là số nguyên chẵn, số ảnh là $360^\circ/\theta-1$ (bằng 3 khi $90^\circ$).""", 2,
  ex=[E(r"""Mirror 1 lies along the $x$-axis and mirror 2 along the $y$-axis (both facing the first quadrant). A point object is at $P=(4.0\ \text{cm},\,3.0\ \text{cm})$. Give the positions of the three images and the distance from $P$ to the double image $P_3'$.""",
        r"""Gương 1 nằm dọc trục $x$ và gương 2 dọc trục $y$ (cả hai hướng về góc phần tư thứ nhất). Một vật điểm ở $P=(4{,}0\ \text{cm};\,3{,}0\ \text{cm})$. Cho biết vị trí ba ảnh và khoảng cách từ $P$ tới ảnh kép $P_3'$.""",
        r"""$P_1'=(4.0,-3.0)$, $P_2'=(-4.0,3.0)$, $P_3'=(-4.0,-3.0)$ cm; $PP_3'=10.0\ \text{cm}$""",
        r"""A plane mirror sends each point to its mirror image ($s'=-s$). Mirror 1 ($y=0$) flips $y$: $P_1'=(4.0,-3.0)$. Mirror 2 ($x=0$) flips $x$: $P_2'=(-4.0,3.0)$. Mirror 2 acting on $P_1'$ flips $x$ again: $P_3'=(-4.0,-3.0)$. Distance: $\sqrt{8.0^2+6.0^2}=10.0$ cm.""",
        r"""Gương phẳng biến mỗi điểm thành điểm đối xứng qua gương ($s'=-s$). Gương 1 ($y=0$) đổi dấu $y$: $P_1'=(4{,}0;-3{,}0)$. Gương 2 ($x=0$) đổi dấu $x$: $P_2'=(-4{,}0;3{,}0)$. Gương 2 tác dụng lên $P_1'$ lại đổi dấu $x$: $P_3'=(-4{,}0;-3{,}0)$. Khoảng cách: $\sqrt{8{,}0^2+6{,}0^2}=10{,}0$ cm.""",
        chk="rel(sqrt(8.0**2 + 6.0**2), 10.0)")]),

S(10, ("Point object in a concave spherical mirror", "Vật điểm trước gương cầu lõm"),
  r"""Now a concave mirror: centre of curvature $C$, radius $R$, vertex $V$, optic axis through $C$ and $V$. A ray from $P$ hits the mirror at $B$, where the normal is the radius $CB$; it reflects with equal angles $\theta$ and crosses the axis at $P'$. Exterior-angle theorem in triangles $PBC$ and $P'BC$: $\phi=\alpha+\theta$ and $\beta=\phi+\theta$. Eliminate $\theta$: $\alpha+\beta=2\phi$.

The tangents are $\tan\alpha=h/(s-\delta)$, $\tan\beta=h/(s'-\delta)$, $\tan\phi=h/(R-\delta)$. For **paraxial rays** (close to the axis, small angles) $\delta\to0$ and $\alpha=h/s$, $\beta=h/s'$, $\phi=h/R$. Substituting and cancelling $h$:
$$\frac1s+\frac1{s'}=\frac2R.$$
Since $\alpha$ has dropped out, all paraxial rays from $P$ meet at the same $P'$. Rays far from the axis do not (spherical aberration). Signs: $P$, $P'$ and $C$ are all on the outgoing (front) side, so $s$, $s'$ and $R$ are positive here.""",
  r"""Bây giờ là gương cầu lõm: tâm cong $C$, bán kính $R$, đỉnh $V$, quang trục đi qua $C$ và $V$. Một tia từ $P$ tới gương tại $B$, nơi pháp tuyến là bán kính $CB$; nó phản xạ với hai góc bằng nhau $\theta$ và cắt trục tại $P'$. Định lý góc ngoài trong các tam giác $PBC$ và $P'BC$: $\phi=\alpha+\theta$ và $\beta=\phi+\theta$. Khử $\theta$: $\alpha+\beta=2\phi$.

Các tang là $\tan\alpha=h/(s-\delta)$, $\tan\beta=h/(s'-\delta)$, $\tan\phi=h/(R-\delta)$. Với **tia cận trục** (gần trục, góc nhỏ) thì $\delta\to0$ và $\alpha=h/s$, $\beta=h/s'$, $\phi=h/R$. Thay vào và giản ước $h$:
$$\frac1s+\frac1{s'}=\frac2R.$$
Vì $\alpha$ đã biến mất, mọi tia cận trục từ $P$ gặp nhau tại cùng một điểm $P'$. Các tia xa trục thì không (quang sai cầu). Về dấu: $P$, $P'$ và $C$ đều ở phía ánh sáng ló (phía trước gương), nên ở đây $s$, $s'$ và $R$ đều dương.""", 3,
  why=(r"""The mirror equation is the first of the three object–image formulas of the chapter; the derivation shows why it is only valid for paraxial rays.""",
       r"""Phương trình gương là công thức đầu tiên trong ba công thức vật – ảnh của chương; phép chứng minh cho thấy vì sao nó chỉ đúng với tia cận trục."""),
  ex=[]),

S(11, ("Focal point and focal length of a concave mirror", "Tiêu điểm và tiêu cự của gương cầu lõm"),
  r"""Let the object go to infinity: the incident rays are parallel to the axis and $\frac1\infty+\frac1{s'}=\frac2R$ gives $s'=R/2$. That point is the **focal point** $F$, and $f=FV=R/2$ is the **focal length**. Middle figure: all parallel rays reflect through $F$. Right figure, by reversibility of light: rays from $F$ reflect into a parallel beam ($s'=\infty$). The mirror equation becomes
$$\frac1s+\frac1{s'}=\frac1f,\qquad f=\frac R2.$$
A concave mirror has $R>0$, so $f>0$. The same formula, with the same form, will hold for thin lenses.""",
  r"""Cho vật ra xa vô cùng: các tia tới song song với trục và $\frac1\infty+\frac1{s'}=\frac2R$ cho $s'=R/2$. Điểm đó là **tiêu điểm** $F$, và $f=FV=R/2$ là **tiêu cự**. Hình giữa: mọi tia song song phản xạ đi qua $F$. Hình phải, theo tính thuận nghịch của ánh sáng: các tia đi từ $F$ phản xạ thành chùm song song ($s'=\infty$). Phương trình gương trở thành
$$\frac1s+\frac1{s'}=\frac1f,\qquad f=\frac R2.$$
Gương cầu lõm có $R>0$, nên $f>0$. Công thức này, với cùng dạng, cũng đúng cho thấu kính mỏng.""", 3,
  why=(r"""$1/s+1/s'=1/f$ with $f=R/2$ is used in almost every mirror question; forgetting the factor 2 between $R$ and $f$ is a common mistake.""",
       r"""$1/s+1/s'=1/f$ với $f=R/2$ được dùng trong hầu hết các bài về gương; quên thừa số 2 giữa $R$ và $f$ là lỗi thường gặp."""),
  ex=[E(r"""A concave mirror forms a sharp image of the Sun 18.0 cm in front of the mirror. (a) What is its radius of curvature? (b) Where is the image of a small object placed 54.0 cm in front of this mirror?""",
        r"""Một gương cầu lõm tạo ảnh rõ nét của Mặt Trời ở phía trước gương 18,0 cm. (a) Bán kính cong của gương là bao nhiêu? (b) Ảnh của một vật nhỏ đặt trước gương 54,0 cm nằm ở đâu?""",
        (r"""(a) $R=36.0\ \text{cm}$; (b) $s'=27.0\ \text{cm}$ (real, in front)""", r"""(a) $R=36{,}0\ \text{cm}$; (b) $s'=27{,}0\ \text{cm}$ (ảnh thật, phía trước gương)"""),
        r"""(a) The Sun is at $s=\infty$, so its image is at $s'=f=18.0$ cm and $R=2f=36.0$ cm. (b) $\frac1{s'}=\frac1{18.0}-\frac1{54.0}=\frac{2}{54.0}$, so $s'=27.0$ cm, positive: a real image in front of the mirror.""",
        r"""(a) Mặt Trời ở $s=\infty$, nên ảnh của nó ở $s'=f=18{,}0$ cm và $R=2f=36{,}0$ cm. (b) $\frac1{s'}=\frac1{18{,}0}-\frac1{54{,}0}=\frac{2}{54{,}0}$, nên $s'=27{,}0$ cm, dương: ảnh thật ở phía trước gương.""",
        chk=["rel(2*18.0, 36.0)", "rel(1/(1/18.0 - 1/54.0), 27.0)"])]),

S(12, ("Extended object in a concave mirror; headlamp example", "Vật mở rộng trước gương cầu lõm; ví dụ dây tóc đèn pha"),
  r"""The ray from $Q$ to the vertex $V$ reflects symmetrically about the axis. The beige triangle ($y$, $s$) and the blue triangle ($y'$, $s'$) are similar, with $y'$ below the axis, so
$$m=\frac{y'}{y}=-\frac{s'}{s}.$$
With $s$ and $s'$ both positive, $m<0$: a real image is inverted.

Example: a filament $s=10.0$ cm in front of the mirror is imaged on a wall $s'=3.00$ m $=300$ cm in front of it (both positive: real object, real image). (a) $\frac1f=\frac1{10.0}+\frac1{300}=\frac{31}{300}\ \text{cm}^{-1}$, so $f=9.68$ cm and $R=2f=19.4$ cm. (b) $m=-\frac{300}{10.0}=-30.0$, so $y'=-30.0\times5.00$ mm $=-150$ mm: an inverted image 15.0 cm tall. The filament sits just outside $F$, which is why the image is so far away and so large. In the sketch $C$ (19.4 cm) is indeed beyond the filament. Mistake to avoid: forgetting to convert 3.00 m to centimetres.""",
  r"""Tia từ $Q$ tới đỉnh $V$ phản xạ đối xứng qua trục. Tam giác màu be ($y$, $s$) và tam giác màu xanh ($y'$, $s'$) đồng dạng, với $y'$ ở dưới trục, nên
$$m=\frac{y'}{y}=-\frac{s'}{s}.$$
Khi $s$ và $s'$ cùng dương thì $m<0$: ảnh thật là ảnh ngược chiều.

Ví dụ: một dây tóc ở trước gương $s=10{,}0$ cm cho ảnh trên bức tường ở trước gương $s'=3{,}00$ m $=300$ cm (cả hai dương: vật thật, ảnh thật). (a) $\frac1f=\frac1{10{,}0}+\frac1{300}=\frac{31}{300}\ \text{cm}^{-1}$, nên $f=9{,}68$ cm và $R=2f=19{,}4$ cm. (b) $m=-\frac{300}{10{,}0}=-30{,}0$, nên $y'=-30{,}0\times5{,}00$ mm $=-150$ mm: ảnh ngược chiều cao 15,0 cm. Dây tóc nằm ngay ngoài $F$, vì thế ảnh ở rất xa và rất lớn. Trên hình vẽ, $C$ (19,4 cm) đúng là nằm xa hơn dây tóc. Lỗi cần tránh: quên đổi 3,00 m ra centimét.""", 3,
  why=(r"""This is the exam format: find $f$ or $R$ from $s$ and $s'$, then $m$ and the image height with its sign.""",
       r"""Đây là dạng đề thi: tìm $f$ hoặc $R$ từ $s$ và $s'$, rồi $m$ và chiều cao ảnh kèm dấu."""),
  ex=[E(r"""An object 0.600 cm tall is 16.5 cm in front of a concave mirror with radius of curvature 22.0 cm. Find the position, height, orientation and nature of the image. (cf. Young and Freedman 34.5)""",
        r"""Một vật cao 0,600 cm đặt trước một gương cầu lõm có bán kính cong 22,0 cm, cách gương 16,5 cm. Tìm vị trí, chiều cao, chiều và tính chất của ảnh. (xem Young và Freedman 34.5)""",
        (r"""$s'=33.0\ \text{cm}$, $m=-2.00$, $y'=-1.20\ \text{cm}$: real, inverted, enlarged""", r"""$s'=33{,}0\ \text{cm}$, $m=-2{,}00$, $y'=-1{,}20\ \text{cm}$: ảnh thật, ngược chiều, phóng to"""),
        r"""$f=R/2=11.0$ cm. $\frac1{s'}=\frac1{11.0}-\frac1{16.5}=\frac{1.5-1}{16.5}=\frac{1}{33.0}$, so $s'=+33.0$ cm (real, in front). $m=-\frac{33.0}{16.5}=-2.00$, $y'=-2.00\times0.600=-1.20$ cm: inverted and twice as tall. The object is between $F$ and $C$, as expected for an enlarged real image.""",
        r"""$f=R/2=11{,}0$ cm. $\frac1{s'}=\frac1{11{,}0}-\frac1{16{,}5}=\frac{1{,}5-1}{16{,}5}=\frac{1}{33{,}0}$, nên $s'=+33{,}0$ cm (ảnh thật, phía trước gương). $m=-\frac{33{,}0}{16{,}5}=-2{,}00$, $y'=-2{,}00\times0{,}600=-1{,}20$ cm: ngược chiều và cao gấp đôi. Vật nằm giữa $F$ và $C$, đúng như mong đợi với ảnh thật phóng to.""",
        chk=["rel(1/(1/11.0 - 1/16.5), 33.0)", "rel(-33.0/16.5*0.600, -1.20)"])]),

S(13, ("Convex mirror: image, focal point and focal length", "Gương cầu lồi: ảnh, tiêu điểm và tiêu cự"),
  r"""For a convex mirror the centre $C$ is behind the mirror, not on the outgoing side, so $R<0$. Repeating the geometry (top left) gives the **same** equations, $\frac1s+\frac1{s'}=\frac2R$ and $m=-\frac{s'}{s}$; the signs do the work. With $s>0$ we get $s'<0$: the image $P'$ is behind the mirror, virtual. Bottom left: the image $Q'$ is erect and smaller.

Right: parallel rays reflect as if they came from a **virtual focal point** $F$ behind the mirror, at $f=R/2<0$; rays aimed at $F$ reflect parallel. So $\frac1s+\frac1{s'}=\frac1f$ with $f<0$. A convex mirror always gives a virtual, erect, reduced image of a real object, with a wide field of view: shop security mirrors and car side mirrors.""",
  r"""Với gương cầu lồi, tâm $C$ ở phía sau gương, không ở phía ánh sáng ló, nên $R<0$. Lặp lại phép dựng hình học (trên bên trái) cho **cùng** các phương trình, $\frac1s+\frac1{s'}=\frac2R$ và $m=-\frac{s'}{s}$; các dấu tự làm phần việc còn lại. Với $s>0$ ta được $s'<0$: ảnh $P'$ ở sau gương, là ảnh ảo. Dưới bên trái: ảnh $Q'$ cùng chiều và nhỏ hơn vật.

Bên phải: các tia song song phản xạ như thể đi ra từ một **tiêu điểm ảo** $F$ sau gương, tại $f=R/2<0$; các tia hướng tới $F$ phản xạ thành song song. Vậy $\frac1s+\frac1{s'}=\frac1f$ với $f<0$. Gương cầu lồi luôn cho vật thật một ảnh ảo, cùng chiều, nhỏ hơn vật, với thị trường rộng: gương an ninh trong cửa hàng và gương chiếu hậu ô tô.""", 3,
  why=(r"""Exam questions on convex mirrors are lost by writing $f=+R/2$ with $R$ positive; the focal length of a convex mirror is negative.""",
       r"""Các câu thi về gương cầu lồi hay bị mất điểm vì viết $f=+R/2$ với $R$ dương; tiêu cự của gương cầu lồi là âm."""),
  ex=[E(r"""A silvered Christmas-tree ball has a diameter of 8.00 cm. An object is 20.0 cm in front of its surface. Find the image position and the lateral magnification. (cf. Young and Freedman 34.8, numbers changed)""",
        r"""Một quả cầu trang trí cây thông mạ bạc có đường kính 8,00 cm. Một vật ở trước bề mặt quả cầu 20,0 cm. Tìm vị trí ảnh và độ phóng đại ngang. (xem Young và Freedman 34.8, đã đổi số)""",
        r"""$s'=-1.82\ \text{cm}$, $m=+0.0909$""",
        r"""Convex mirror: $R=-4.00$ cm, $f=R/2=-2.00$ cm. $\frac1{s'}=\frac1{-2.00}-\frac1{20.0}=-0.550\ \text{cm}^{-1}$, $s'=-1.82$ cm: virtual, 1.82 cm behind the surface. $m=-\frac{s'}{s}=\frac{1.82}{20.0}=+0.0909$: erect and about 11 times smaller.""",
        r"""Gương cầu lồi: $R=-4{,}00$ cm, $f=R/2=-2{,}00$ cm. $\frac1{s'}=\frac1{-2{,}00}-\frac1{20{,}0}=-0{,}550\ \text{cm}^{-1}$, $s'=-1{,}82$ cm: ảnh ảo, sau bề mặt 1,82 cm. $m=-\frac{s'}{s}=\frac{1{,}82}{20{,}0}=+0{,}0909$: cùng chiều và nhỏ hơn vật khoảng 11 lần.""",
        chk=["rel(1/(1/(-2.00) - 1/20.0), -1.82, 1e-2)", "rel(-(1/(1/(-2.00) - 1/20.0))/20.0, 0.0909, 1e-2)"]),
      E(r"""A convex mirror has $f=-12.0$ cm. Where must a real object be placed so that its image is half as tall as the object? Where is the image?""",
        r"""Một gương cầu lồi có $f=-12{,}0$ cm. Phải đặt một vật thật ở đâu để ảnh cao bằng một nửa vật? Ảnh nằm ở đâu?""",
        r"""$s=12.0\ \text{cm}$, $s'=-6.0\ \text{cm}$""",
        r"""A convex mirror gives an erect image, so $m=+\frac12=-\frac{s'}{s}$ and $s'=-\frac s2$. Then $\frac1s-\frac2s=-\frac1s=\frac1f$, so $s=-f=12.0$ cm and $s'=-6.0$ cm (virtual, 6.0 cm behind the mirror). Rule to remember: the half-size image of a convex mirror is obtained for $s=|f|$.""",
        r"""Gương cầu lồi cho ảnh cùng chiều, nên $m=+\frac12=-\frac{s'}{s}$ và $s'=-\frac s2$. Khi đó $\frac1s-\frac2s=-\frac1s=\frac1f$, nên $s=-f=12{,}0$ cm và $s'=-6{,}0$ cm (ảnh ảo, sau gương 6,0 cm). Quy tắc cần nhớ: gương cầu lồi cho ảnh bằng nửa vật khi $s=|f|$.""",
        chk=["rel(1/(1/12.0 + 1/(-6.0)), -12.0)", "rel(-(-6.0)/12.0, 0.5)"])]),

S(14, ("Graphical method for mirrors: the four principal rays", "Phương pháp vẽ cho gương: bốn tia chính"),
  r"""To locate the image without algebra, draw rays from the top $Q$ of the object. Concave mirror:

- Ray 1, parallel to the axis, reflects through $F$.
- Ray 2, through $F$, reflects parallel to the axis.
- Ray 3, through $C$, hits the surface normally and returns along itself.
- Ray 4, to the vertex $V$, reflects symmetrically about the axis.

Convex mirror: the same four rays, but "through $F$" becomes "appears to come from $F$" (ray 1) or "aimed at $F$" (ray 2), and ray 3 is aimed at $C$ behind the mirror; the reflected rays are extended backwards (dashed) to find $Q'$. Two rays are enough; a third one checks the drawing. On the left the image is real and inverted, between $C$ and $F$; on the right it is virtual, erect and smaller, between $V$ and $F$.""",
  r"""Để tìm ảnh mà không cần đại số, vẽ các tia từ đỉnh $Q$ của vật. Gương cầu lõm:

- Tia 1, song song với trục, phản xạ đi qua $F$.
- Tia 2, đi qua $F$, phản xạ song song với trục.
- Tia 3, đi qua $C$, tới mặt gương theo phương pháp tuyến và phản xạ ngược lại đường cũ.
- Tia 4, tới đỉnh $V$, phản xạ đối xứng qua trục.

Gương cầu lồi: cũng bốn tia đó, nhưng "đi qua $F$" trở thành "có vẻ đi ra từ $F$" (tia 1) hoặc "hướng tới $F$" (tia 2), và tia 3 hướng tới $C$ phía sau gương; các tia phản xạ được kéo dài ngược lại (nét đứt) để tìm $Q'$. Hai tia là đủ; tia thứ ba dùng để kiểm tra hình vẽ. Bên trái ảnh thật, ngược chiều, nằm giữa $C$ và $F$; bên phải ảnh ảo, cùng chiều, nhỏ hơn, nằm giữa $V$ và $F$.""", 3,
  why=(r"""Exam questions often ask for a principal-ray diagram as a check of the calculation; a correct sketch also catches sign errors.""",
       r"""Đề thi thường yêu cầu vẽ đường đi tia chính để kiểm tra phép tính; một hình vẽ đúng cũng giúp phát hiện lỗi dấu."""),
  ex=[E(r"""Can a convex mirror form a real image of a real object? Answer with ray 1 and with the mirror equation.""",
        r"""Gương cầu lồi có thể tạo ảnh thật của một vật thật không? Trả lời bằng tia 1 và bằng phương trình gương.""",
        (r"""No""", r"""Không"""),
        r"""Ray 1 (parallel) reflects away from the axis, as if from $F$ behind the mirror; every reflected ray diverges, so the rays never meet in front of the mirror. Algebra: $f<0$ and $s>0$ give $\frac1{s'}=\frac1f-\frac1s<0$, so $s'<0$ always: the image is always virtual.""",
        r"""Tia 1 (song song) phản xạ ra xa trục, như thể đi ra từ $F$ sau gương; mọi tia phản xạ đều phân kỳ, nên chúng không bao giờ gặp nhau ở phía trước gương. Đại số: $f<0$ và $s>0$ cho $\frac1{s'}=\frac1f-\frac1s<0$, nên luôn có $s'<0$: ảnh luôn là ảnh ảo.""",
        chk=None)]),

S(15, ("Concave mirror: four object positions", "Gương cầu lõm: bốn vị trí của vật"),
  r"""The same concave mirror, $R=20$ cm and $f=10$ cm, with the object at four distances. Check each panel with $\frac1{s'}=\frac1{10}-\frac1s$:

- $s=30$ cm: $s'=15$ cm, $m=-0.5$. All principal rays can be drawn; real, inverted, reduced.
- $s=20$ cm $=R$ (object at $C$): $s'=20$ cm, $m=-1$. Ray 3 through $C$ cannot be drawn (it is vertical and misses the mirror); real, inverted, same size.
- $s=10$ cm $=f$ (object at $F$): $s'=\infty$. Ray 2 cannot be drawn; the outgoing rays are parallel, the image is at infinity.
- $s=5$ cm (inside $F$): $s'=-10$ cm, $m=+2$. Virtual, erect, enlarged: the make-up or shaving mirror.""",
  r"""Cùng một gương cầu lõm, $R=20$ cm và $f=10$ cm, với vật ở bốn khoảng cách. Kiểm tra từng hình bằng $\frac1{s'}=\frac1{10}-\frac1s$:

- $s=30$ cm: $s'=15$ cm, $m=-0{,}5$. Vẽ được cả bốn tia chính; ảnh thật, ngược chiều, nhỏ hơn vật.
- $s=20$ cm $=R$ (vật ở $C$): $s'=20$ cm, $m=-1$. Không vẽ được tia 3 qua $C$ (nó thẳng đứng và không tới gương); ảnh thật, ngược chiều, bằng vật.
- $s=10$ cm $=f$ (vật ở $F$): $s'=\infty$. Không vẽ được tia 2; các tia ló song song, ảnh ở vô cùng.
- $s=5$ cm (trong khoảng $F$): $s'=-10$ cm, $m=+2$. Ảnh ảo, cùng chiều, phóng to: gương trang điểm hay gương cạo râu.""", 3,
  why=(r""""Describe the image when the object is beyond $C$, at $C$, at $F$, inside $F$" is a standard exam question.""",
       r""""Mô tả ảnh khi vật ở ngoài $C$, tại $C$, tại $F$, trong khoảng $F$" là câu hỏi thi tiêu chuẩn."""),
  ex=[E(r"""A dentist wants an erect image magnified 2.00 times of a tooth 1.25 cm from a small mirror. (a) Concave or convex mirror? (b) Find its focal length and radius of curvature. (cf. Young and Freedman 34.13)""",
        r"""Một nha sĩ muốn có ảnh cùng chiều phóng đại 2,00 lần của một chiếc răng cách gương nhỏ 1,25 cm. (a) Gương cầu lõm hay lồi? (b) Tìm tiêu cự và bán kính cong của gương. (xem Young và Freedman 34.13)""",
        (r"""(a) concave; (b) $f=2.50\ \text{cm}$, $R=5.00\ \text{cm}$""", r"""(a) gương cầu lõm; (b) $f=2{,}50\ \text{cm}$, $R=5{,}00\ \text{cm}$"""),
        r"""(a) An erect, **enlarged** image needs a concave mirror with the object inside $F$ (last panel); a convex mirror only reduces. (b) $m=+2.00=-\frac{s'}{s}$ gives $s'=-2.50$ cm. $\frac1f=\frac1{1.25}+\frac1{-2.50}=0.800-0.400=0.400\ \text{cm}^{-1}$, so $f=2.50$ cm and $R=2f=5.00$ cm.""",
        r"""(a) Ảnh cùng chiều và **phóng to** cần gương cầu lõm với vật nằm trong khoảng $F$ (hình cuối); gương cầu lồi chỉ cho ảnh nhỏ hơn. (b) $m=+2{,}00=-\frac{s'}{s}$ cho $s'=-2{,}50$ cm. $\frac1f=\frac1{1{,}25}+\frac1{-2{,}50}=0{,}800-0{,}400=0{,}400\ \text{cm}^{-1}$, nên $f=2{,}50$ cm và $R=2f=5{,}00$ cm.""",
        chk=["rel(1/(1/1.25 + 1/(-2.50)), 2.50)", "rel(2*2.50, 5.00)"])]),

S(16, ("Point object at a spherical refracting surface", "Vật điểm trước mặt khúc xạ cầu"),
  r"""A convex surface separates medium $a$ (object side) from medium $b$, with $n_a<n_b$. The ray $PB$ refracts at $B$, where the normal is the radius $CB$: Snell's law $n_a\sin\theta_a=n_b\sin\theta_b$. Exterior angles: $\theta_a=\alpha+\phi$ (triangle $PBC$) and $\phi=\beta+\theta_b$ (triangle $BCP'$).

For paraxial rays (all angles $\ll1$; the slide's "$\ll$" is missing the 1) $\sin\theta\approx\theta$ and $\tan\theta\approx\theta$, so $n_a\theta_a=n_b\theta_b$. Eliminating $\theta_a$, $\theta_b$ gives $n_a\alpha+n_b\beta=(n_b-n_a)\phi$. With $\alpha=h/s$, $\beta=h/s'$, $\phi=h/R$:
$$\frac{n_a}{s}+\frac{n_b}{s'}=\frac{n_b-n_a}{R}.$$
$n_a$ is always the index of the medium of the **incoming** light, $n_b$ of the **outgoing** light. Here $P'$ and $C$ are on the outgoing side, so $s$, $s'$ and $R$ are all positive.""",
  r"""Một mặt lồi ngăn cách môi trường $a$ (phía vật) với môi trường $b$, với $n_a<n_b$. Tia $PB$ khúc xạ tại $B$, nơi pháp tuyến là bán kính $CB$: định luật Snell $n_a\sin\theta_a=n_b\sin\theta_b$. Góc ngoài: $\theta_a=\alpha+\phi$ (tam giác $PBC$) và $\phi=\beta+\theta_b$ (tam giác $BCP'$).

Với tia cận trục (mọi góc $\ll1$; trên slide thiếu số 1 sau dấu "$\ll$") thì $\sin\theta\approx\theta$ và $\tan\theta\approx\theta$, nên $n_a\theta_a=n_b\theta_b$. Khử $\theta_a$, $\theta_b$ được $n_a\alpha+n_b\beta=(n_b-n_a)\phi$. Với $\alpha=h/s$, $\beta=h/s'$, $\phi=h/R$:
$$\frac{n_a}{s}+\frac{n_b}{s'}=\frac{n_b-n_a}{R}.$$
$n_a$ luôn là chiết suất của môi trường chứa ánh sáng **tới**, $n_b$ của môi trường chứa ánh sáng **ló**. Ở đây $P'$ và $C$ nằm ở phía ánh sáng ló, nên $s$, $s'$ và $R$ đều dương.""", 3,
  why=(r"""This single formula contains the plane surface (slide 18), the apparent depth (slide 21) and, applied twice, the lensmaker's equation (slide 26).""",
       r"""Công thức duy nhất này chứa cả mặt phẳng (slide 18), độ sâu biểu kiến (slide 21) và, khi dùng hai lần, công thức thợ làm kính (slide 26)."""),
  ex=[E(r"""For the glass rod of slide 19 ($n=1.52$ in air, convex end with $R=2.00$ cm): (a) where do rays parallel to the axis converge inside the glass? (b) where must a point object be placed in air so that the rays inside the glass are parallel?""",
        r"""Với thanh thủy tinh ở slide 19 ($n=1{,}52$ trong không khí, đầu lồi có $R=2{,}00$ cm): (a) các tia song song với trục hội tụ ở đâu trong thủy tinh? (b) phải đặt vật điểm trong không khí ở đâu để các tia trong thủy tinh song song?""",
        r"""(a) $s'=5.85\ \text{cm}$; (b) $s=3.85\ \text{cm}$""",
        r"""(a) $s=\infty$: $\frac{1.52}{s'}=\frac{0.52}{2.00}$, so $s'=\frac{1.52\times2.00}{0.52}=5.85$ cm. (b) $s'=\infty$: $\frac{1.00}{s}=\frac{0.52}{2.00}$, so $s=\frac{2.00}{0.52}=3.85$ cm. A single refracting surface has two **different** focal distances, because the media on the two sides differ; a thin lens in air has the same $f$ on both sides.""",
        r"""(a) $s=\infty$: $\frac{1{,}52}{s'}=\frac{0{,}52}{2{,}00}$, nên $s'=\frac{1{,}52\times2{,}00}{0{,}52}=5{,}85$ cm. (b) $s'=\infty$: $\frac{1{,}00}{s}=\frac{0{,}52}{2{,}00}$, nên $s=\frac{2{,}00}{0{,}52}=3{,}85$ cm. Một mặt khúc xạ đơn có hai tiêu cự **khác nhau**, vì môi trường hai bên khác nhau; thấu kính mỏng trong không khí có cùng $f$ ở hai phía.""",
        chk=["rel(1.52*2.00/0.52, 5.85, 1e-2)", "rel(1.00*2.00/0.52, 3.85, 1e-2)"])]),

S(17, ("Extended object at a spherical refracting surface: magnification", "Vật mở rộng trước mặt khúc xạ cầu: độ phóng đại"),
  r"""Two rays from $Q$: one through $C$ crosses the surface along the normal and is not deviated; one to the vertex $V$ refracts with $n_a\sin\theta_a=n_b\sin\theta_b$. They meet at $Q'$. From the figure $\tan\theta_a=y/s$ and $\tan\theta_b=-y'/s'$ (the minus sign because $y'$ is below the axis). For small angles $\tan\theta\approx\sin\theta$, so Snell's law gives $\frac{n_ay}{s}=-\frac{n_by'}{s'}$ and
$$m=\frac{y'}{y}=-\frac{n_as'}{n_bs}.$$
Warning: this is **not** $-s'/s$; the ratio of indices stays in the formula.""",
  r"""Hai tia từ $Q$: một tia đi qua $C$ cắt mặt cầu theo pháp tuyến nên không bị lệch; một tia tới đỉnh $V$ khúc xạ theo $n_a\sin\theta_a=n_b\sin\theta_b$. Chúng gặp nhau tại $Q'$. Từ hình vẽ $\tan\theta_a=y/s$ và $\tan\theta_b=-y'/s'$ (dấu trừ vì $y'$ ở dưới trục). Với góc nhỏ $\tan\theta\approx\sin\theta$, nên định luật Snell cho $\frac{n_ay}{s}=-\frac{n_by'}{s'}$ và
$$m=\frac{y'}{y}=-\frac{n_as'}{n_bs}.$$
Cảnh báo: đây **không** phải $-s'/s$; tỉ số chiết suất vẫn còn trong công thức.""", 3,
  why=(r"""Forgetting $n_a/n_b$ in the magnification of a refracting surface is a typical error in the glass-rod and fish-bowl problems.""",
       r"""Quên $n_a/n_b$ trong độ phóng đại của mặt khúc xạ là lỗi điển hình trong các bài thanh thủy tinh và bể cá cầu."""),
  ex=[E(r"""The left end of a long glass rod ($n=1.60$) is a convex hemisphere of radius 4.00 cm. An arrow 1.50 mm tall stands on the axis 24.0 cm to the left of the vertex, in air. Find the position and height of the image. Erect or inverted? (cf. Young and Freedman 34.26)""",
        r"""Đầu trái của một thanh thủy tinh dài ($n=1{,}60$) là bán cầu lồi bán kính 4,00 cm. Một mũi tên cao 1,50 mm đặt trên trục, cách đỉnh 24,0 cm về bên trái, trong không khí. Tìm vị trí và chiều cao của ảnh. Ảnh cùng chiều hay ngược chiều? (xem Young và Freedman 34.26)""",
        (r"""$s'=14.8\ \text{cm}$ inside the glass, $y'=-0.577\ \text{mm}$ (inverted)""", r"""$s'=14{,}8\ \text{cm}$ trong thủy tinh, $y'=-0{,}577\ \text{mm}$ (ngược chiều)"""),
        r"""$n_a=1.00$, $n_b=1.60$, $R=+4.00$ cm ($C$ in the glass, outgoing side), $s=24.0$ cm. $\frac{1.60}{s'}=\frac{0.60}{4.00}-\frac{1}{24.0}=0.1500-0.0417=0.1083\ \text{cm}^{-1}$, so $s'=14.8$ cm (real). $m=-\frac{1.00\times14.8}{1.60\times24.0}=-0.385$, $y'=-0.385\times1.50=-0.577$ mm: inverted, reduced.""",
        r"""$n_a=1{,}00$, $n_b=1{,}60$, $R=+4{,}00$ cm ($C$ ở trong thủy tinh, phía ánh sáng ló), $s=24{,}0$ cm. $\frac{1{,}60}{s'}=\frac{0{,}60}{4{,}00}-\frac{1}{24{,}0}=0{,}1500-0{,}0417=0{,}1083\ \text{cm}^{-1}$, nên $s'=14{,}8$ cm (ảnh thật). $m=-\frac{1{,}00\times14{,}8}{1{,}60\times24{,}0}=-0{,}385$, $y'=-0{,}385\times1{,}50=-0{,}577$ mm: ngược chiều, nhỏ hơn vật.""",
        chk=["rel(1.60/(0.60/4.00 - 1/24.0), 14.8, 1e-2)", "rel(-(1.60/(0.60/4.00 - 1/24.0))/(1.60*24.0)*1.50, -0.577, 1e-2)"])]),

S(18, ("Plane refracting surface as the limit R → ∞", "Mặt khúc xạ phẳng là giới hạn R → ∞"),
  r"""The slide's title reads oddly; it means: **a plane surface is a spherical surface with $R=\infty$**. Then the right side of the formula vanishes:
$$\frac{n_a}{s}+\frac{n_b}{s'}=0\quad\Rightarrow\quad s'=-\frac{n_b}{n_a}s.$$
$s'$ is negative: the image is virtual, on the incoming side, as on slide 6. The magnification is $m=-\frac{n_as'}{n_bs}=-\frac{n_a}{n_bs}\left(-\frac{n_b}{n_a}s\right)=+1$: a plane refracting surface gives an erect image with the same lateral size; only the distance changes.""",
  r"""Tiêu đề slide đọc hơi lạ; ý của nó là: **mặt phẳng là mặt cầu có $R=\infty$**. Khi đó vế phải của công thức bằng không:
$$\frac{n_a}{s}+\frac{n_b}{s'}=0\quad\Rightarrow\quad s'=-\frac{n_b}{n_a}s.$$
$s'$ âm: ảnh ảo, nằm ở phía ánh sáng tới, như ở slide 6. Độ phóng đại $m=-\frac{n_as'}{n_bs}=-\frac{n_a}{n_bs}\left(-\frac{n_b}{n_a}s\right)=+1$: mặt khúc xạ phẳng cho ảnh cùng chiều, cùng kích thước ngang; chỉ khoảng cách thay đổi.""", 2,
  ex=[E(r"""A speck of dirt is 3.50 cm below the flat surface of a block of ice ($n=1.309$). How deep does it appear when viewed from above at normal incidence? (cf. Young and Freedman 34.19)""",
        r"""Một hạt bụi nằm sâu 3,50 cm dưới mặt phẳng của một khối băng ($n=1{,}309$). Nhìn từ trên xuống theo phương vuông góc, hạt bụi có vẻ sâu bao nhiêu? (xem Young và Freedman 34.19)""",
        r"""$2.67\ \text{cm}$""",
        r"""Light goes from ice to air: $n_a=1.309$, $n_b=1.00$, $s=3.50$ cm. $s'=-\frac{n_b}{n_a}s=-\frac{3.50}{1.309}=-2.67$ cm: a virtual image 2.67 cm below the surface.""",
        r"""Ánh sáng đi từ băng ra không khí: $n_a=1{,}309$, $n_b=1{,}00$, $s=3{,}50$ cm. $s'=-\frac{n_b}{n_a}s=-\frac{3{,}50}{1{,}309}=-2{,}67$ cm: ảnh ảo nằm dưới bề mặt 2,67 cm.""",
        chk="rel(3.50/1.309, 2.67, 1e-2)")]),

S(19, ("Example: image formed by a glass rod in air", "Ví dụ: ảnh tạo bởi thanh thủy tinh trong không khí"),
  r"""Data: $n_a=1.00$ (air), $n_b=1.52$, $R=+2.00$ cm (the centre $C$ is inside the glass, on the outgoing side), $s=+8.00$ cm.

(a) $\frac{1.00}{8.00}+\frac{1.52}{s'}=\frac{1.52-1.00}{2.00}=0.260\ \text{cm}^{-1}$, so $\frac{1.52}{s'}=0.260-0.125=0.135\ \text{cm}^{-1}$ and $s'=+11.3$ cm. Positive: a real image inside the rod, 11.3 cm from the vertex, where the rays in the figure cross.

(b) $m=-\frac{n_as'}{n_bs}=-\frac{1.00\times11.3}{1.52\times8.00}=-0.926$: inverted and slightly smaller. Key concept: the image position depends on the object position, on $R$ and on both indices.""",
  r"""Dữ kiện: $n_a=1{,}00$ (không khí), $n_b=1{,}52$, $R=+2{,}00$ cm (tâm $C$ ở trong thủy tinh, phía ánh sáng ló), $s=+8{,}00$ cm.

(a) $\frac{1{,}00}{8{,}00}+\frac{1{,}52}{s'}=\frac{1{,}52-1{,}00}{2{,}00}=0{,}260\ \text{cm}^{-1}$, nên $\frac{1{,}52}{s'}=0{,}260-0{,}125=0{,}135\ \text{cm}^{-1}$ và $s'=+11{,}3$ cm. Dương: ảnh thật trong thanh, cách đỉnh 11,3 cm, nơi các tia trên hình cắt nhau.

(b) $m=-\frac{n_as'}{n_bs}=-\frac{1{,}00\times11{,}3}{1{,}52\times8{,}00}=-0{,}926$: ngược chiều và nhỏ hơn vật một chút. Ý chính: vị trí ảnh phụ thuộc vị trí vật, $R$ và cả hai chiết suất.""", 3,
  why=(r"""A direct exam template: identify $n_a$, $n_b$ and the sign of $R$, then solve for $s'$ and compute $m$ with the index ratio.""",
       r"""Một mẫu đề thi trực tiếp: xác định $n_a$, $n_b$ và dấu của $R$, rồi giải $s'$ và tính $m$ với tỉ số chiết suất."""),
  ex=[E(r"""The same rod in air ($n=1.52$, $R=2.00$ cm), but the object is now only 3.00 cm from the vertex. Find $s'$ and $m$. Real or virtual?""",
        r"""Cùng thanh thủy tinh trong không khí ($n=1{,}52$, $R=2{,}00$ cm), nhưng vật bây giờ chỉ cách đỉnh 3,00 cm. Tìm $s'$ và $m$. Ảnh thật hay ảo?""",
        (r"""$s'=-20.7\ \text{cm}$, $m=+4.55$ (virtual, erect)""", r"""$s'=-20{,}7\ \text{cm}$, $m=+4{,}55$ (ảnh ảo, cùng chiều)"""),
        r"""$\frac{1.52}{s'}=0.260-\frac{1}{3.00}=0.260-0.333=-0.0733\ \text{cm}^{-1}$, so $s'=-20.7$ cm: virtual, 20.7 cm to the left of the vertex, in the air. $m=-\frac{1.00\times(-20.7)}{1.52\times3.00}=+4.55$: erect and enlarged. The object is inside the first focal distance 3.85 cm (exercise of slide 16), so the surface cannot make the rays converge.""",
        r"""$\frac{1{,}52}{s'}=0{,}260-\frac{1}{3{,}00}=0{,}260-0{,}333=-0{,}0733\ \text{cm}^{-1}$, nên $s'=-20{,}7$ cm: ảnh ảo, cách đỉnh 20,7 cm về bên trái, trong không khí. $m=-\frac{1{,}00\times(-20{,}7)}{1{,}52\times3{,}00}=+4{,}55$: cùng chiều và phóng to. Vật nằm trong tiêu cự thứ nhất 3,85 cm (bài tập ở slide 16), nên mặt cầu không thể làm các tia hội tụ.""",
        chk=["rel(1.52/(0.52/2.00 - 1/3.00), -20.7, 1e-2)", "rel(-(1.52/(0.52/2.00 - 1/3.00))/(1.52*3.00), 4.55, 1e-2)"])]),

S(20, ("Example: the glass rod in water", "Ví dụ: thanh thủy tinh trong nước"),
  r"""Same rod, now in water: $n_a=1.33$, $n_b=1.52$, $R=+2.00$ cm, $s=8.00$ cm.

$\frac{1.33}{8.00}+\frac{1.52}{s'}=\frac{1.52-1.33}{2.00}=0.0950\ \text{cm}^{-1}$, so $\frac{1.52}{s'}=0.0950-0.166=-0.0713\ \text{cm}^{-1}$ and $s'=-21.3$ cm. Negative: the image is **virtual**, 21.3 cm to the left of the vertex, in the water (the dashed lines in the figure). $m=-\frac{1.33\times(-21.3)}{1.52\times8.00}=+2.33$: erect and enlarged.

Physics: the index step 1.33 → 1.52 is small, so the surface bends rays much less than in air; the rays still diverge inside the glass. Key concept: converging refracted rays give a real image, diverging ones a virtual image.""",
  r"""Cùng thanh thủy tinh, bây giờ đặt trong nước: $n_a=1{,}33$, $n_b=1{,}52$, $R=+2{,}00$ cm, $s=8{,}00$ cm.

$\frac{1{,}33}{8{,}00}+\frac{1{,}52}{s'}=\frac{1{,}52-1{,}33}{2{,}00}=0{,}0950\ \text{cm}^{-1}$, nên $\frac{1{,}52}{s'}=0{,}0950-0{,}166=-0{,}0713\ \text{cm}^{-1}$ và $s'=-21{,}3$ cm. Âm: ảnh **ảo**, cách đỉnh 21,3 cm về bên trái, trong nước (các đường nét đứt trên hình). $m=-\frac{1{,}33\times(-21{,}3)}{1{,}52\times8{,}00}=+2{,}33$: cùng chiều và phóng to.

Vật lý: bước nhảy chiết suất 1,33 → 1,52 nhỏ, nên mặt cầu làm lệch tia ít hơn nhiều so với trong không khí; các tia vẫn phân kỳ trong thủy tinh. Ý chính: tia khúc xạ hội tụ cho ảnh thật, tia phân kỳ cho ảnh ảo.""", 3,
  why=(r"""The same geometry gives a real image in air and a virtual one in water: the surrounding medium matters, a frequent conceptual exam question.""",
       r"""Cùng một hình học cho ảnh thật trong không khí và ảnh ảo trong nước: môi trường xung quanh có vai trò quan trọng, một câu hỏi khái niệm thường gặp trong đề thi."""),
  ex=[E(r"""The same rod ($n=1.52$, $R=2.00$ cm) is placed in a liquid of index 1.20, with the object again 8.00 cm from the vertex. Find $s'$ and $m$.""",
        r"""Cùng thanh thủy tinh ($n=1{,}52$, $R=2{,}00$ cm) được đặt trong một chất lỏng có chiết suất 1,20, vật vẫn cách đỉnh 8,00 cm. Tìm $s'$ và $m$.""",
        r"""$s'=152\ \text{cm}$, $m=-15.0$""",
        r"""$\frac{1.20}{8.00}+\frac{1.52}{s'}=\frac{0.32}{2.00}=0.160\ \text{cm}^{-1}$, so $\frac{1.52}{s'}=0.160-0.150=0.0100\ \text{cm}^{-1}$ and $s'=152$ cm: real, far inside the rod. $m=-\frac{1.20\times152}{1.52\times8.00}=-15.0$: inverted and much larger. Here the object is just outside the first focal distance of the surface.""",
        r"""$\frac{1{,}20}{8{,}00}+\frac{1{,}52}{s'}=\frac{0{,}32}{2{,}00}=0{,}160\ \text{cm}^{-1}$, nên $\frac{1{,}52}{s'}=0{,}160-0{,}150=0{,}0100\ \text{cm}^{-1}$ và $s'=152$ cm: ảnh thật, ở sâu trong thanh. $m=-\frac{1{,}20\times152}{1{,}52\times8{,}00}=-15{,}0$: ngược chiều và lớn hơn nhiều. Ở đây vật nằm ngay ngoài tiêu cự thứ nhất của mặt cầu.""",
        chk=["rel(1.52/(0.32/2.00 - 1.20/8.00), 152, 1e-2)", "rel(-1.20*152/(1.52*8.00), -15.0, 1e-2)"])]),

S(21, ("Example: apparent depth of a swimming pool", "Ví dụ: độ sâu biểu kiến của bể bơi"),
  r"""Looking straight down into a pool 2.00 m deep. The light goes from the bottom $P$, through water, into air: $n_a=1.33$, $n_b=1.00$, $s=2.00$ m, plane surface ($R=\infty$).
$$s'=-\frac{n_b}{n_a}s=-\frac{1.00}{1.33}\times2.00\ \text{m}=-1.50\ \text{m}.$$
The pool appears only 1.50 m deep: the image $P'Q'$ of the bottom is virtual and raised, with $m=1$ (the tile has the same width). This is valid near normal incidence (paraxial rays); at an oblique angle the pool looks even shallower. Classic mistake: multiplying by 1.33 and answering 2.66 m. From air an underwater object always looks **closer** to the surface.""",
  r"""Nhìn thẳng xuống một bể bơi sâu 2,00 m. Ánh sáng đi từ đáy $P$, qua nước, ra không khí: $n_a=1{,}33$, $n_b=1{,}00$, $s=2{,}00$ m, mặt phẳng ($R=\infty$).
$$s'=-\frac{n_b}{n_a}s=-\frac{1{,}00}{1{,}33}\times2{,}00\ \text{m}=-1{,}50\ \text{m}.$$
Bể có vẻ chỉ sâu 1,50 m: ảnh $P'Q'$ của đáy bể là ảnh ảo và được nâng lên, với $m=1$ (viên gạch có cùng bề rộng). Kết quả này đúng khi nhìn gần vuông góc (tia cận trục); nhìn xiên thì bể có vẻ còn nông hơn. Lỗi kinh điển: nhân với 1,33 và trả lời 2,66 m. Nhìn từ không khí, vật dưới nước luôn có vẻ **gần** mặt nước hơn.""", 3,
  why=(r"""Apparent depth (real depth divided by $n$) is one of the most frequent short exam questions of this chapter.""",
       r"""Độ sâu biểu kiến (độ sâu thật chia cho $n$) là một trong những câu hỏi ngắn thường gặp nhất của chương này."""),
  ex=[E(r"""A swimmer 1.00 m below the surface of a pool ($n=1.33$) looks up at a diving board directly overhead. The image of the board formed by the water surface is 6.00 m above the swimmer. How high is the board really above the water? (cf. Young and Freedman 34.21, numbers changed)""",
        r"""Một người bơi ở độ sâu 1,00 m dưới mặt nước bể bơi ($n=1{,}33$) nhìn lên tấm ván nhảy ngay phía trên. Ảnh của tấm ván tạo bởi mặt nước ở cao hơn người bơi 6,00 m. Tấm ván thật sự cao bao nhiêu so với mặt nước? (xem Young và Freedman 34.21, đã đổi số)""",
        r"""$3.76\ \text{m}$""",
        r"""The image is $6.00-1.00=5.00$ m above the surface. Now the light goes from air into water: $n_a=1.00$, $n_b=1.33$. The image is on the incoming (air) side, so $s'=-5.00$ m. $\frac{1.00}{s}+\frac{1.33}{-5.00}=0$ gives $s=\frac{5.00}{1.33}=3.76$ m. Seen from under water, things above the surface look **higher** than they are.""",
        r"""Ảnh ở cao hơn mặt nước $6{,}00-1{,}00=5{,}00$ m. Bây giờ ánh sáng đi từ không khí vào nước: $n_a=1{,}00$, $n_b=1{,}33$. Ảnh nằm ở phía ánh sáng tới (không khí), nên $s'=-5{,}00$ m. $\frac{1{,}00}{s}+\frac{1{,}33}{-5{,}00}=0$ cho $s=\frac{5{,}00}{1{,}33}=3{,}76$ m. Nhìn từ dưới nước, các vật ở trên mặt nước có vẻ **cao** hơn thực tế.""",
        chk="rel(5.00/1.33, 3.76, 1e-2)")]),

S(22, ("Properties of a thin lens", "Tính chất của thấu kính mỏng"),
  r"""A lens is two refracting surfaces; a **thin lens** is one whose thickness we can neglect. For a converging lens a beam parallel to the axis converges to the **second focal point** $F_2$ (left figure): the image of a very distant object is real and sits at $F_2$. Rays through the **first focal point** $F_1$ emerge parallel (right figure). The focal length $f$ is measured from the lens centre; for a thin lens with the same medium on both sides it is the same on both sides; it is **positive** for a converging lens.""",
  r"""Thấu kính gồm hai mặt khúc xạ; **thấu kính mỏng** là thấu kính có bề dày có thể bỏ qua. Với thấu kính hội tụ, chùm tia song song với trục hội tụ tại **tiêu điểm thứ hai** $F_2$ (hình trái): ảnh của vật ở rất xa là ảnh thật và nằm tại $F_2$. Các tia đi qua **tiêu điểm thứ nhất** $F_1$ ló ra song song (hình phải). Tiêu cự $f$ đo từ quang tâm; với thấu kính mỏng có cùng môi trường ở hai bên thì tiêu cự bằng nhau ở hai phía; tiêu cự **dương** với thấu kính hội tụ.""", 3,
  why=(r"""$F_1$ and $F_2$ are the reference points of every lens ray diagram; mixing them up gives wrong diagrams, especially for diverging lenses.""",
       r"""$F_1$ và $F_2$ là các điểm mốc của mọi hình vẽ đường đi tia qua thấu kính; nhầm chúng sẽ cho hình sai, nhất là với thấu kính phân kỳ."""),
  ex=[]),

S(23, ("Converging lens: object–image relation and magnification", "Thấu kính hội tụ: hệ thức vật – ảnh và độ phóng đại"),
  r"""Two rays from $Q$: ray $QA$ parallel to the axis refracts through $F_2$; ray $QOQ'$ through the centre $O$ goes straight. They meet at $Q'$.

- Triangles $PQO$ and $P'Q'O$: $\frac ys=-\frac{y'}{s'}$, so $m=\frac{y'}{y}=-\frac{s'}{s}$.
- Triangles $OAF_2$ and $P'Q'F_2$: $\frac yf=-\frac{y'}{s'-f}$, so $\frac{y'}{y}=-\frac{s'-f}{f}$.

Equate the two: $\frac{s'}{s}=\frac{s'-f}{f}$, so $s'f=ss'-sf$; divide by $ss'f$:
$$\frac1s+\frac1{s'}=\frac1f,\qquad m=-\frac{s'}{s}.$$
Exactly the mirror equation, but now $s'>0$ means an image **behind** the lens. Here $s$ and $s'$ are both positive, so $m<0$: real, inverted image.""",
  r"""Hai tia từ $Q$: tia $QA$ song song với trục khúc xạ đi qua $F_2$; tia $QOQ'$ qua quang tâm $O$ truyền thẳng. Chúng gặp nhau tại $Q'$.

- Tam giác $PQO$ và $P'Q'O$: $\frac ys=-\frac{y'}{s'}$, nên $m=\frac{y'}{y}=-\frac{s'}{s}$.
- Tam giác $OAF_2$ và $P'Q'F_2$: $\frac yf=-\frac{y'}{s'-f}$, nên $\frac{y'}{y}=-\frac{s'-f}{f}$.

Cho hai biểu thức bằng nhau: $\frac{s'}{s}=\frac{s'-f}{f}$, nên $s'f=ss'-sf$; chia cho $ss'f$:
$$\frac1s+\frac1{s'}=\frac1f,\qquad m=-\frac{s'}{s}.$$
Đúng là phương trình gương, nhưng bây giờ $s'>0$ nghĩa là ảnh ở **phía sau** thấu kính. Ở đây $s$ và $s'$ đều dương, nên $m<0$: ảnh thật, ngược chiều.""", 3,
  why=(r"""The thin-lens equation and $m=-s'/s$ are the most used formulas of the chapter in the final exam.""",
       r"""Công thức thấu kính mỏng và $m=-s'/s$ là các công thức được dùng nhiều nhất của chương trong bài thi cuối kỳ."""),
  ex=[E(r"""A converging lens with $f=20.0$ cm forms an inverted image 3.00 cm tall of a real object 2.00 cm tall. Find the object and image distances. (cf. Young and Freedman 34.32, numbers changed)""",
        r"""Một thấu kính hội tụ có $f=20{,}0$ cm tạo ảnh ngược chiều cao 3,00 cm của một vật thật cao 2,00 cm. Tìm khoảng cách vật và khoảng cách ảnh. (xem Young và Freedman 34.32, đã đổi số)""",
        r"""$s=33.3\ \text{cm}$, $s'=50.0\ \text{cm}$""",
        r"""Inverted: $m=-\frac{3.00}{2.00}=-1.50=-\frac{s'}{s}$, so $s'=1.50s$. Then $\frac1s+\frac1{1.50s}=\frac{1}{s}\left(1+\frac23\right)=\frac1{20.0}$, so $s=20.0\times\frac53=33.3$ cm and $s'=1.50\times33.3=50.0$ cm (real, behind the lens). Check: the object is between $f$ and $2f$, giving an enlarged real image.""",
        r"""Ngược chiều: $m=-\frac{3{,}00}{2{,}00}=-1{,}50=-\frac{s'}{s}$, nên $s'=1{,}50s$. Khi đó $\frac1s+\frac1{1{,}50s}=\frac{1}{s}\left(1+\frac23\right)=\frac1{20{,}0}$, nên $s=20{,}0\times\frac53=33{,}3$ cm và $s'=1{,}50\times33{,}3=50{,}0$ cm (ảnh thật, sau thấu kính). Kiểm tra: vật nằm giữa $f$ và $2f$, cho ảnh thật phóng to.""",
        chk=["rel(20.0*(1 + 1/1.50), 33.3, 1e-2)", "rel(1/(1/20.0 - 1/(20.0*(1 + 1/1.50))), 50.0, 1e-2)"])]),

S(24, ("Diverging lens", "Thấu kính phân kỳ"),
  r"""A diverging lens has a **negative** focal length (a negative lens), and its focal points are swapped relative to a converging lens. Parallel rays leave the lens as if they came from the second focal point $F_2$, which is now on the **incoming** side (top figure). Rays converging toward the first focal point $F_1$, on the outgoing side, emerge parallel (bottom figure). The same equations hold, with $f<0$.

Rule of thumb: thicker at the centre than at the edges means converging ($f>0$); thicker at the edges means diverging ($f<0$). This holds for a glass lens in air, i.e. when the lens index is larger than that of the surroundings; in a denser medium the roles are reversed.""",
  r"""Thấu kính phân kỳ có tiêu cự **âm** (thấu kính âm), và các tiêu điểm của nó đổi chỗ so với thấu kính hội tụ. Các tia song song ló ra như thể đi ra từ tiêu điểm thứ hai $F_2$, bây giờ nằm ở phía ánh sáng **tới** (hình trên). Các tia hội tụ về phía tiêu điểm thứ nhất $F_1$, ở phía ánh sáng ló, sẽ ló ra song song (hình dưới). Các công thức vẫn giữ nguyên, với $f<0$.

Quy tắc nhanh: dày ở giữa hơn ở mép là thấu kính hội tụ ($f>0$); dày ở mép hơn ở giữa là thấu kính phân kỳ ($f<0$). Điều này đúng với thấu kính thủy tinh trong không khí, tức là khi chiết suất thấu kính lớn hơn chiết suất môi trường xung quanh; trong môi trường chiết quang hơn thì vai trò bị đảo ngược.""", 3,
  why=(r"""Forgetting the minus sign of $f$ for a diverging lens turns a virtual image into a fake real one; check: a diverging lens never gives a real image of a real object.""",
       r"""Quên dấu trừ của $f$ với thấu kính phân kỳ sẽ biến ảnh ảo thành một ảnh thật sai; kiểm tra: thấu kính phân kỳ không bao giờ cho ảnh thật của vật thật."""),
  ex=[E(r"""An object is 30.0 cm in front of a diverging lens with $f=-15.0$ cm. Find the image distance and the magnification, and describe the image.""",
        r"""Một vật đặt trước một thấu kính phân kỳ có $f=-15{,}0$ cm, cách thấu kính 30,0 cm. Tìm khoảng cách ảnh và độ phóng đại, và mô tả ảnh.""",
        (r"""$s'=-10.0\ \text{cm}$, $m=+0.333$: virtual, erect, reduced""", r"""$s'=-10{,}0\ \text{cm}$, $m=+0{,}333$: ảnh ảo, cùng chiều, nhỏ hơn vật"""),
        r"""$\frac1{s'}=\frac1{-15.0}-\frac1{30.0}=-\frac{3}{30.0}$, so $s'=-10.0$ cm: virtual, 10.0 cm in front of the lens (object side). $m=-\frac{-10.0}{30.0}=+0.333$: erect and three times smaller.""",
        r"""$\frac1{s'}=\frac1{-15{,}0}-\frac1{30{,}0}=-\frac{3}{30{,}0}$, nên $s'=-10{,}0$ cm: ảnh ảo, ở trước thấu kính 10,0 cm (cùng phía với vật). $m=-\frac{-10{,}0}{30{,}0}=+0{,}333$: cùng chiều và nhỏ hơn vật ba lần.""",
        chk=["rel(1/(1/(-15.0) - 1/30.0), -10.0)", "rel(-(-10.0)/30.0, 1/3.0)"])]),

S(25, ("Types of lenses", "Các loại thấu kính"),
  r"""Converging lenses (thicker at the centre): meniscus, planoconvex, double convex. Diverging lenses (thicker at the edges): meniscus, planoconcave, double concave. Both lists contain a meniscus (one convex and one concave face): which one it is depends on which face is more strongly curved, i.e. on where the lens is thicker. (The slide writes "lenes" for "lenses".)""",
  r"""Thấu kính hội tụ (dày ở giữa): thấu kính khum (mặt khum), phẳng – lồi, hai mặt lồi. Thấu kính phân kỳ (dày ở mép): thấu kính khum, phẳng – lõm, hai mặt lõm. Cả hai danh sách đều có thấu kính khum (một mặt lồi, một mặt lõm): nó là loại nào phụ thuộc mặt nào cong hơn, tức là thấu kính dày hơn ở đâu. (Slide viết "lenes" thay cho "lenses".)""", 2),

S(26, ("The lensmaker's equation", "Công thức thợ làm kính"),
  r"""Apply the refracting-surface formula twice. Surface 1 (air → glass): $\frac{n_a}{s_1}+\frac{n_b}{s_1'}=\frac{n_b-n_a}{R_1}$. Surface 2 (glass → air): $\frac{n_b}{s_2}+\frac{n_c}{s_2'}=\frac{n_c-n_b}{R_2}$. Put $n_a=n_c=1$ and $n_b=n$.

The image $P'$ of surface 1 is the object of surface 2. It lies on the outgoing side of surface 2, so it is a virtual object for it and, with thickness $t\to0$, $s_2=-s_1'$ (the slide uses this step without writing it). The two equations become $\frac1{s_1}+\frac n{s_1'}=\frac{n-1}{R_1}$ and $-\frac n{s_1'}+\frac1{s_2'}=\frac{1-n}{R_2}$. Add them: the $n/s_1'$ terms cancel, and with $s=s_1$, $s'=s_2'$:
$$\frac1s+\frac1{s'}=(n-1)\left(\frac1{R_1}-\frac1{R_2}\right)=\frac1f.$$
$R_1$ is the surface met first by the light, and both radii follow Rule 3. (The slide writes "Lensmarker's".) For a lens in a medium of index $n_m$, replace $n$ by $n/n_m$.""",
  r"""Áp dụng công thức mặt khúc xạ hai lần. Mặt 1 (không khí → thủy tinh): $\frac{n_a}{s_1}+\frac{n_b}{s_1'}=\frac{n_b-n_a}{R_1}$. Mặt 2 (thủy tinh → không khí): $\frac{n_b}{s_2}+\frac{n_c}{s_2'}=\frac{n_c-n_b}{R_2}$. Đặt $n_a=n_c=1$ và $n_b=n$.

Ảnh $P'$ của mặt 1 là vật của mặt 2. Nó nằm ở phía ánh sáng ló của mặt 2, nên là vật ảo đối với mặt này và, với bề dày $t\to0$, $s_2=-s_1'$ (slide dùng bước này mà không viết ra). Hai phương trình trở thành $\frac1{s_1}+\frac n{s_1'}=\frac{n-1}{R_1}$ và $-\frac n{s_1'}+\frac1{s_2'}=\frac{1-n}{R_2}$. Cộng lại: các số hạng $n/s_1'$ triệt tiêu, và với $s=s_1$, $s'=s_2'$:
$$\frac1s+\frac1{s'}=(n-1)\left(\frac1{R_1}-\frac1{R_2}\right)=\frac1f.$$
$R_1$ là mặt mà ánh sáng gặp trước, và cả hai bán kính tuân theo Quy tắc 3. (Slide viết "Lensmarker's".) Với thấu kính trong môi trường chiết suất $n_m$, thay $n$ bằng $n/n_m$.""", 3,
  why=(r"""The lensmaker's equation links the shape of a lens to its focal length; the signs of $R_1$ and $R_2$ are where students lose marks.""",
       r"""Công thức thợ làm kính liên hệ hình dạng thấu kính với tiêu cự; dấu của $R_1$ và $R_2$ là chỗ bạn hay mất điểm."""),
  ex=[E(r"""An insect 3.75 mm tall is 22.5 cm to the left of a thin planoconvex lens ($n=1.70$). The left face is flat and the right face has a radius of magnitude 13.0 cm. (a) Find the focal length, the image position and the image height. (b) What changes if the lens is turned around? (cf. Young and Freedman 34.29)""",
        r"""Một con côn trùng cao 3,75 mm ở bên trái một thấu kính mỏng phẳng – lồi ($n=1{,}70$), cách 22,5 cm. Mặt trái phẳng và mặt phải có bán kính độ lớn 13,0 cm. (a) Tìm tiêu cự, vị trí ảnh và chiều cao ảnh. (b) Điều gì thay đổi nếu lật ngược thấu kính? (xem Young và Freedman 34.29)""",
        (r"""$f=18.6\ \text{cm}$, $s'=106\ \text{cm}$, $y'=-17.7\ \text{mm}$ (real, inverted); same result when reversed""", r"""$f=18{,}6\ \text{cm}$, $s'=106\ \text{cm}$, $y'=-17{,}7\ \text{mm}$ (ảnh thật, ngược chiều); lật thấu kính cho cùng kết quả"""),
        r"""(a) $R_1=\infty$; the centre of the right face is on the incoming side, so $R_2=-13.0$ cm. $\frac1f=0.70\left(0+\frac1{13.0}\right)$, $f=18.6$ cm. $\frac1{s'}=\frac1{18.57}-\frac1{22.5}=0.00940\ \text{cm}^{-1}$, $s'=106$ cm (real). $m=-\frac{106.4}{22.5}=-4.73$, $y'=-4.73\times3.75=-17.7$ mm: inverted. (b) Reversed: $R_1=+13.0$ cm, $R_2=\infty$, the same $\frac1f$, hence the same image. A thin lens has the same $f$ whichever face meets the light first.""",
        r"""(a) $R_1=\infty$; tâm của mặt phải ở phía ánh sáng tới, nên $R_2=-13{,}0$ cm. $\frac1f=0{,}70\left(0+\frac1{13{,}0}\right)$, $f=18{,}6$ cm. $\frac1{s'}=\frac1{18{,}57}-\frac1{22{,}5}=0{,}00940\ \text{cm}^{-1}$, $s'=106$ cm (ảnh thật). $m=-\frac{106{,}4}{22{,}5}=-4{,}73$, $y'=-4{,}73\times3{,}75=-17{,}7$ mm: ngược chiều. (b) Lật ngược: $R_1=+13{,}0$ cm, $R_2=\infty$, cùng $\frac1f$, do đó cùng ảnh. Thấu kính mỏng có cùng $f$ dù mặt nào gặp ánh sáng trước.""",
        chk=["rel(13.0/0.70, 18.6, 1e-2)", "rel(1/(0.70/13.0 - 1/22.5), 106, 1e-2)", "rel(-(1/(0.70/13.0 - 1/22.5))/22.5*3.75, -17.7, 1e-2)"])]),

S(27, ("Example: focal length of a double convex lens", "Ví dụ: tiêu cự của thấu kính hai mặt lồi"),
  r"""Both radii have magnitude 10 cm, $n=1.52$, light from the left. First surface: its centre $C_1$ is on the right, the outgoing side, so $R_1=+10$ cm. Second surface: $C_2$ is on the left, the incoming side, so $R_2=-10$ cm.
$$\frac1f=(1.52-1)\left(\frac1{10\ \text{cm}}-\frac1{-10\ \text{cm}}\right)=0.52\times0.20\ \text{cm}^{-1}=0.104\ \text{cm}^{-1},\qquad f=9.6\ \text{cm}.$$
Positive: converging, as the shape says. In the figure $s$ and $s'$ are positive, so $m$ is negative. Typical mistake: taking $R_2=+10$ cm, which gives $\frac1f=0$, an absurd "no-power" lens.""",
  r"""Cả hai bán kính có độ lớn 10 cm, $n=1{,}52$, ánh sáng từ bên trái. Mặt thứ nhất: tâm $C_1$ ở bên phải, phía ánh sáng ló, nên $R_1=+10$ cm. Mặt thứ hai: $C_2$ ở bên trái, phía ánh sáng tới, nên $R_2=-10$ cm.
$$\frac1f=(1{,}52-1)\left(\frac1{10\ \text{cm}}-\frac1{-10\ \text{cm}}\right)=0{,}52\times0{,}20\ \text{cm}^{-1}=0{,}104\ \text{cm}^{-1},\qquad f=9{,}6\ \text{cm}.$$
Dương: thấu kính hội tụ, đúng như hình dạng cho thấy. Trên hình $s$ và $s'$ dương, nên $m$ âm. Lỗi điển hình: lấy $R_2=+10$ cm, cho $\frac1f=0$, một thấu kính "không có độ tụ" vô lý.""", 3,
  why=(r"""The standard lensmaker application; the sign of $R_2$ for a double convex lens is the classic trap.""",
       r"""Ứng dụng tiêu chuẩn của công thức thợ làm kính; dấu của $R_2$ cho thấu kính hai mặt lồi là bẫy kinh điển."""),
  ex=[E(r"""A converging meniscus lens ($n=1.52$) has spherical faces of radii 4.00 cm and 7.00 cm, both centres of curvature on the outgoing side. An object is 24.0 cm to the left of the lens. Find $f$, the image position and the magnification. (cf. Young and Freedman 34.31)""",
        r"""Một thấu kính khum hội tụ ($n=1{,}52$) có hai mặt cầu bán kính 4,00 cm và 7,00 cm, cả hai tâm cong đều ở phía ánh sáng ló. Một vật ở bên trái thấu kính, cách 24,0 cm. Tìm $f$, vị trí ảnh và độ phóng đại. (xem Young và Freedman 34.31)""",
        r"""$f=17.9\ \text{cm}$, $s'=71.2\ \text{cm}$, $m=-2.97$""",
        r"""Both radii are positive. For a converging meniscus the more curved face (4.00 cm) meets the light first: $R_1=+4.00$ cm, $R_2=+7.00$ cm. $\frac1f=0.52\left(\frac1{4.00}-\frac1{7.00}\right)=0.52\times0.1071=0.0557\ \text{cm}^{-1}$, $f=17.9$ cm. $\frac1{s'}=0.0557-\frac1{24.0}=0.0140\ \text{cm}^{-1}$, $s'=71.2$ cm. $m=-\frac{71.2}{24.0}=-2.97$: real, inverted, enlarged.""",
        r"""Cả hai bán kính đều dương. Với thấu kính khum hội tụ, mặt cong hơn (4,00 cm) gặp ánh sáng trước: $R_1=+4{,}00$ cm, $R_2=+7{,}00$ cm. $\frac1f=0{,}52\left(\frac1{4{,}00}-\frac1{7{,}00}\right)=0{,}52\times0{,}1071=0{,}0557\ \text{cm}^{-1}$, $f=17{,}9$ cm. $\frac1{s'}=0{,}0557-\frac1{24{,}0}=0{,}0140\ \text{cm}^{-1}$, $s'=71{,}2$ cm. $m=-\frac{71{,}2}{24{,}0}=-2{,}97$: ảnh thật, ngược chiều, phóng to.""",
        chk=["rel(1/(0.52*(1/4.00 - 1/7.00)), 17.9, 1e-2)", "rel(1/(0.52*(1/4.00 - 1/7.00) - 1/24.0), 71.2, 1e-2)", "rel(-(1/(0.52*(1/4.00 - 1/7.00) - 1/24.0))/24.0, -2.97, 1e-2)"])]),

S(28, ("Example: focal length of a double concave lens", "Ví dụ: tiêu cự của thấu kính hai mặt lõm"),
  r"""Same magnitudes, double concave. The first surface is hollow toward the incoming light, so its centre $C_1$ is on the incoming side, $R_1=-10$ cm; $C_2$ is on the outgoing side, $R_2=+10$ cm (as written on the slide).
$$\frac1f=0.52\left(\frac1{-10\ \text{cm}}-\frac1{10\ \text{cm}}\right)=-0.104\ \text{cm}^{-1},\qquad f=-9.6\ \text{cm}.$$
A diverging lens with the same $|f|$ as the convex one. The figures repeat slide 24: parallel rays seem to come from $F_2$; rays aimed at $F_1$ emerge parallel.""",
  r"""Cùng độ lớn bán kính, thấu kính hai mặt lõm. Mặt thứ nhất lõm về phía ánh sáng tới, nên tâm $C_1$ ở phía ánh sáng tới, $R_1=-10$ cm; $C_2$ ở phía ánh sáng ló, $R_2=+10$ cm (như ghi trên slide).
$$\frac1f=0{,}52\left(\frac1{-10\ \text{cm}}-\frac1{10\ \text{cm}}\right)=-0{,}104\ \text{cm}^{-1},\qquad f=-9{,}6\ \text{cm}.$$
Thấu kính phân kỳ có cùng $|f|$ với thấu kính lồi. Các hình lặp lại slide 24: tia song song có vẻ đi ra từ $F_2$; tia hướng tới $F_1$ ló ra song song.""", 3,
  why=(r"""The sign of $f$ comes out of the radii automatically when Rule 3 is applied; no need to "remember" that concave lenses diverge.""",
       r"""Dấu của $f$ tự động suy ra từ các bán kính khi áp dụng Quy tắc 3; không cần "nhớ" rằng thấu kính lõm là phân kỳ."""),
  ex=[E(r"""The double convex lens of slide 27 ($n=1.52$, $|R_1|=|R_2|=10.0$ cm) is put under water ($n=1.33$). What is its focal length now?""",
        r"""Thấu kính hai mặt lồi ở slide 27 ($n=1{,}52$, $|R_1|=|R_2|=10{,}0$ cm) được đặt trong nước ($n=1{,}33$). Tiêu cự của nó bây giờ là bao nhiêu?""",
        r"""$f=35.0\ \text{cm}$""",
        r"""Redo slide 26 with $n_a=n_c=1.33$: $\frac1f=\left(\frac{n}{n_m}-1\right)\left(\frac1{R_1}-\frac1{R_2}\right)=\left(\frac{1.52}{1.33}-1\right)\times0.200=0.1429\times0.200=0.0286\ \text{cm}^{-1}$, so $f=35.0$ cm. Still converging, but much weaker (9.6 cm in air), because the index contrast is small. Same physics as slide 20.""",
        r"""Làm lại slide 26 với $n_a=n_c=1{,}33$: $\frac1f=\left(\frac{n}{n_m}-1\right)\left(\frac1{R_1}-\frac1{R_2}\right)=\left(\frac{1{,}52}{1{,}33}-1\right)\times0{,}200=0{,}1429\times0{,}200=0{,}0286\ \text{cm}^{-1}$, nên $f=35{,}0$ cm. Vẫn hội tụ, nhưng yếu hơn nhiều (9,6 cm trong không khí), vì chênh lệch chiết suất nhỏ. Cùng vật lý với slide 20.""",
        chk="rel(1/((1.52/1.33 - 1)*(1/10.0 + 1/10.0)), 35.0, 1e-2)")]),

S(29, ("Graphical method for lenses: three principal rays", "Phương pháp vẽ cho thấu kính: ba tia chính"),
  r"""Converging lens: (1) a ray parallel to the axis refracts through $F_2$; (2) a ray through the centre goes straight on (a thin lens acts there like a thin parallel plate); (3) a ray through $F_1$ emerges parallel to the axis. They meet at $Q'$: a real, inverted image.

Diverging lens: (1) a parallel ray leaves as if it came from $F_2$, on the incoming side; (2) the central ray goes straight; (3) a ray **aimed at** $F_1$, on the far side, emerges parallel. The outgoing rays diverge; their backward extensions meet at $Q'$ between $F_2$ and the lens: virtual, erect, reduced. Draw lenses as a vertical line and do all the bending there.""",
  r"""Thấu kính hội tụ: (1) tia song song với trục khúc xạ đi qua $F_2$; (2) tia qua quang tâm truyền thẳng (ở đó thấu kính mỏng giống một bản mặt song song mỏng); (3) tia qua $F_1$ ló ra song song với trục. Chúng gặp nhau tại $Q'$: ảnh thật, ngược chiều.

Thấu kính phân kỳ: (1) tia song song ló ra như thể đi ra từ $F_2$, ở phía ánh sáng tới; (2) tia qua quang tâm truyền thẳng; (3) tia **hướng tới** $F_1$, ở phía bên kia, ló ra song song. Các tia ló phân kỳ; đường kéo dài ngược của chúng gặp nhau tại $Q'$ giữa $F_2$ và thấu kính: ảnh ảo, cùng chiều, nhỏ hơn vật. Vẽ thấu kính như một đường thẳng đứng và cho các tia đổi hướng tại đó.""", 3,
  why=(r"""Exam questions often require a principal-ray diagram (slide 33 part (b)); three rays meeting at one point is the self-check.""",
       r"""Đề thi thường yêu cầu vẽ đường đi các tia chính (slide 33 câu (b)); ba tia gặp nhau tại một điểm là cách tự kiểm tra."""),
  ex=[]),

S(30, ("Converging lens: object approaching the focal point", "Thấu kính hội tụ: vật tiến dần tới tiêu điểm"),
  r"""Four drawings for a converging lens as the object moves toward $F_1$. Far outside $F_1$: a small real inverted image near $F_2$. Closer: the image is real, larger and farther away (at $s=2f$ the image is at $s'=2f$ with $m=-1$). Closer still: even larger and farther. Object at $F_1$: the outgoing rays are parallel and the image is at infinity. The thin-lens equation says the same thing: as $s\to f^+$, $s'=\frac{sf}{s-f}\to+\infty$.""",
  r"""Bốn hình cho thấu kính hội tụ khi vật tiến dần về $F_1$. Ở rất xa ngoài $F_1$: ảnh thật, ngược chiều, nhỏ, gần $F_2$. Gần hơn: ảnh thật, lớn hơn và xa hơn (khi $s=2f$ ảnh ở $s'=2f$ với $m=-1$). Gần hơn nữa: ảnh còn lớn hơn và xa hơn. Vật tại $F_1$: các tia ló song song và ảnh ở vô cùng. Công thức thấu kính mỏng nói cùng điều đó: khi $s\to f^+$, $s'=\frac{sf}{s-f}\to+\infty$.""", 2),

S(31, ("Converging lens: object inside F, and a virtual object", "Thấu kính hội tụ: vật trong khoảng F, và vật ảo"),
  r"""Left: the object is **inside** the focal point. The outgoing rays still diverge, so they only seem to come from a point in front of the lens: a virtual, erect, enlarged image. This is the magnifying glass.

Right: a **virtual object**. Rays arrive already converging toward the point $O$ behind the lens (for example, made convergent by an earlier lens). The object is on the outgoing side, so by Rule 1 $s<0$. The lens makes them converge sooner: a real image $I$ between the lens and $F_2$, here erect and smaller (computed in slide 32 (d)).""",
  r"""Bên trái: vật nằm **trong khoảng** tiêu điểm. Các tia ló vẫn phân kỳ, nên chúng chỉ có vẻ đi ra từ một điểm ở trước thấu kính: ảnh ảo, cùng chiều, phóng to. Đây chính là kính lúp.

Bên phải: một **vật ảo**. Các tia tới đã hội tụ sẵn về điểm $O$ phía sau thấu kính (ví dụ do một thấu kính trước đó làm hội tụ). Vật nằm ở phía ánh sáng ló, nên theo Quy tắc 1 thì $s<0$. Thấu kính làm chúng hội tụ sớm hơn: ảnh thật $I$ giữa thấu kính và $F_2$, ở đây cùng chiều và nhỏ hơn (tính ở slide 32 (d)).""", 2,
  ex=[E(r"""Light converging toward a point 20.0 cm behind a converging lens with $f=10.0$ cm meets the lens. Where do the rays actually meet, and what is the magnification?""",
        r"""Ánh sáng đang hội tụ về một điểm ở sau thấu kính hội tụ $f=10{,}0$ cm, cách 20,0 cm, thì gặp thấu kính. Các tia thật sự gặp nhau ở đâu, và độ phóng đại bằng bao nhiêu?""",
        r"""$s'=6.67\ \text{cm}$, $m=+0.333$""",
        r"""Virtual object: $s=-20.0$ cm. $\frac1{s'}=\frac1{10.0}-\frac1{-20.0}=\frac{3}{20.0}$, so $s'=6.67$ cm: a real image behind the lens. $m=-\frac{6.67}{-20.0}=+0.333$: erect relative to the virtual object, and three times smaller.""",
        r"""Vật ảo: $s=-20{,}0$ cm. $\frac1{s'}=\frac1{10{,}0}-\frac1{-20{,}0}=\frac{3}{20{,}0}$, nên $s'=6{,}67$ cm: ảnh thật sau thấu kính. $m=-\frac{6{,}67}{-20{,}0}=+0{,}333$: cùng chiều so với vật ảo, và nhỏ hơn ba lần.""",
        chk=["rel(1/(1/10.0 - 1/(-20.0)), 6.67, 1e-2)", "rel(-(1/(1/10.0 - 1/(-20.0)))/(-20.0), 0.333, 1e-2)"])]),

S(32, ("Example: image position and magnification with a converging lens", "Ví dụ: vị trí ảnh và độ phóng đại với thấu kính hội tụ"),
  r"""$f=20$ cm; use $\frac1{s'}=\frac1f-\frac1s$ and $m=-\frac{s'}{s}$.

- (a) $s=50$ cm: $\frac1{s'}=\frac1{20}-\frac1{50}=\frac{3}{100}$, $s'=33.3$ cm, $m=-\frac23$. Real, inverted, reduced.
- (b) $s=20$ cm $=f$: $\frac1{s'}=0$, the image is at infinity (the slide's "$m=\pm\infty$" only means the rays leave parallel).
- (c) $s=15$ cm: $\frac1{s'}=\frac1{20}-\frac1{15}=-\frac1{60}$, $s'=-60$ cm, $m=+4$. Virtual, erect, enlarged.
- (d) $s=-40$ cm (virtual object): $\frac1{s'}=\frac1{20}+\frac1{40}=\frac{3}{40}$, $s'=13.3$ cm, $m=-\frac{13.3}{-40}=+\frac13$. Real, erect, reduced.

Key concept: outside $F$ a real inverted image, at $F$ an image at infinity, inside $F$ a virtual erect image. Ask the class to sketch the ray diagram of each case before computing.""",
  r"""$f=20$ cm; dùng $\frac1{s'}=\frac1f-\frac1s$ và $m=-\frac{s'}{s}$.

- (a) $s=50$ cm: $\frac1{s'}=\frac1{20}-\frac1{50}=\frac{3}{100}$, $s'=33{,}3$ cm, $m=-\frac23$. Ảnh thật, ngược chiều, nhỏ hơn vật.
- (b) $s=20$ cm $=f$: $\frac1{s'}=0$, ảnh ở vô cùng ("$m=\pm\infty$" trên slide chỉ có nghĩa là các tia ló song song).
- (c) $s=15$ cm: $\frac1{s'}=\frac1{20}-\frac1{15}=-\frac1{60}$, $s'=-60$ cm, $m=+4$. Ảnh ảo, cùng chiều, phóng to.
- (d) $s=-40$ cm (vật ảo): $\frac1{s'}=\frac1{20}+\frac1{40}=\frac{3}{40}$, $s'=13{,}3$ cm, $m=-\frac{13{,}3}{-40}=+\frac13$. Ảnh thật, cùng chiều, nhỏ hơn vật.

Ý chính: ngoài $F$ cho ảnh thật ngược chiều, tại $F$ ảnh ở vô cùng, trong khoảng $F$ cho ảnh ảo cùng chiều. Yêu cầu cả lớp phác hình đường đi tia của từng trường hợp trước khi tính.""", 3,
  why=(r"""This four-case table is exactly the kind of question asked in the final; (d) tests whether the sign rules are understood.""",
       r"""Bảng bốn trường hợp này đúng là loại câu hỏi ra trong bài thi cuối kỳ; câu (d) kiểm tra bạn có hiểu quy tắc dấu hay không."""),
  ex=[E(r"""A magnifying glass is a thin converging lens with $f=8.00$ cm held close to the eye. (a) Where must an object be placed so that its image is at the near point, 25.0 cm in front of the eye? (b) If the object is 1.00 mm tall, how tall is the image? (cf. Young and Freedman 34.59)""",
        r"""Một kính lúp là thấu kính hội tụ mỏng $f=8{,}00$ cm đặt sát mắt. (a) Phải đặt vật ở đâu để ảnh nằm ở điểm cực cận, cách mắt 25,0 cm về phía trước? (b) Nếu vật cao 1,00 mm thì ảnh cao bao nhiêu? (xem Young và Freedman 34.59)""",
        r"""(a) $s=6.06\ \text{cm}$; (b) $y'=4.13\ \text{mm}$""",
        r"""(a) The image is virtual, on the object side: $s'=-25.0$ cm. $\frac1s=\frac1{8.00}-\frac1{-25.0}=0.125+0.040=0.165\ \text{cm}^{-1}$, $s=6.06$ cm (inside $F$, as on slide 31). (b) $m=-\frac{-25.0}{6.06}=+4.13$, so $y'=4.13$ mm, erect.""",
        r"""(a) Ảnh là ảnh ảo, cùng phía với vật: $s'=-25{,}0$ cm. $\frac1s=\frac1{8{,}00}-\frac1{-25{,}0}=0{,}125+0{,}040=0{,}165\ \text{cm}^{-1}$, $s=6{,}06$ cm (trong khoảng $F$, như ở slide 31). (b) $m=-\frac{-25{,}0}{6{,}06}=+4{,}13$, nên $y'=4{,}13$ mm, cùng chiều.""",
        chk=["rel(1/(1/8.00 - 1/(-25.0)), 6.06, 1e-2)", "rel(25.0*(1/8.00 + 1/25.0), 4.13, 1e-2)"])]),

S(33, ("Example: image formed by a diverging lens", "Ví dụ: ảnh tạo bởi thấu kính phân kỳ"),
  r"""Parallel rays seem to come from a point 20.0 cm from the lens: that point is $F_2$, so $f=-20.0$ cm. We want an erect virtual image one third as tall: $m=+\frac13=-\frac{s'}{s}$, so $s'=-\frac s3$.

(a) $\frac1s+\frac1{-s/3}=-\frac2s=\frac1{-20.0}$, so $s=40.0$ cm and $s'=-13.3$ cm: the image is 13.3 cm from the lens, on the same side as the object. (b) The principal-ray diagram on the slide: ray 1 parallel, then as if from $F_2$; ray 2 straight through the centre; ray 3 aimed at $F_1$, leaving parallel. Their backward extensions meet at $I$, 13.3 cm from the lens. Key concept: wherever a real object is, a diverging lens gives a virtual, erect, reduced image.""",
  r"""Các tia song song có vẻ đi ra từ một điểm cách thấu kính 20,0 cm: điểm đó là $F_2$, nên $f=-20{,}0$ cm. Ta muốn ảnh ảo cùng chiều cao bằng một phần ba vật: $m=+\frac13=-\frac{s'}{s}$, nên $s'=-\frac s3$.

(a) $\frac1s+\frac1{-s/3}=-\frac2s=\frac1{-20{,}0}$, nên $s=40{,}0$ cm và $s'=-13{,}3$ cm: ảnh cách thấu kính 13,3 cm, cùng phía với vật. (b) Hình vẽ tia chính trên slide: tia 1 song song, rồi như đi ra từ $F_2$; tia 2 qua quang tâm truyền thẳng; tia 3 hướng tới $F_1$, ló ra song song. Đường kéo dài ngược của chúng gặp nhau tại $I$, cách thấu kính 13,3 cm. Ý chính: vật thật ở đâu thì thấu kính phân kỳ cũng cho ảnh ảo, cùng chiều, nhỏ hơn vật.""", 3,
  why=(r"""Reading $f$ from a sentence ("as if the rays came from a point 20.0 cm away") and imposing a magnification are both typical exam steps.""",
       r"""Đọc $f$ từ một câu chữ ("như thể các tia đi ra từ một điểm cách 20,0 cm") và áp đặt một độ phóng đại đều là các bước điển hình trong đề thi."""),
  ex=[]),

S(34, ("Example: an image of an image (two lenses)", "Ví dụ: ảnh của một ảnh (hệ hai thấu kính)"),
  r"""Converging lenses $A$ ($f_A=8.0$ cm) and $B$ ($f_B=6.0$ cm), 36.0 cm apart; object 8.0 cm tall, 12.0 cm to the left of $A$. Work lens by lens.

Lens $A$: $\frac1{s_1'}=\frac1{8.0}-\frac1{12.0}=\frac1{24.0}$, so $s_1'=24.0$ cm and $m_1=-\frac{24.0}{12.0}=-2.0$: the image $I$ is real, inverted, 16.0 cm tall, 24.0 cm to the right of $A$.

Lens $B$: $I$ is its object, at $s_2=36.0-24.0=12.0$ cm. $\frac1{s_2'}=\frac1{6.0}-\frac1{12.0}=\frac1{12.0}$, so $s_2'=12.0$ cm and $m_2=-1.0$.

Total: $m=m_1m_2=(-2.0)(-1.0)=+2.0$. The final image $I'$ is 12.0 cm to the right of $B$, real, **erect** (two inversions), 16.0 cm tall. Note: the key-concept box on this slide is copied from slide 33 (diverging lens) and does not apply here. The right key concept is: the image of the first lens is the object of the second, and the total magnification is the product $m_1m_2$. Classic mistake: measuring $s_2$ from lens $A$ instead of lens $B$.""",
  r"""Hai thấu kính hội tụ $A$ ($f_A=8{,}0$ cm) và $B$ ($f_B=6{,}0$ cm), cách nhau 36,0 cm; vật cao 8,0 cm, ở bên trái $A$ 12,0 cm. Làm lần lượt từng thấu kính.

Thấu kính $A$: $\frac1{s_1'}=\frac1{8{,}0}-\frac1{12{,}0}=\frac1{24{,}0}$, nên $s_1'=24{,}0$ cm và $m_1=-\frac{24{,}0}{12{,}0}=-2{,}0$: ảnh $I$ là ảnh thật, ngược chiều, cao 16,0 cm, ở bên phải $A$ 24,0 cm.

Thấu kính $B$: $I$ là vật của nó, ở $s_2=36{,}0-24{,}0=12{,}0$ cm. $\frac1{s_2'}=\frac1{6{,}0}-\frac1{12{,}0}=\frac1{12{,}0}$, nên $s_2'=12{,}0$ cm và $m_2=-1{,}0$.

Tổng cộng: $m=m_1m_2=(-2{,}0)(-1{,}0)=+2{,}0$. Ảnh cuối $I'$ ở bên phải $B$ 12,0 cm, là ảnh thật, **cùng chiều** (hai lần đảo chiều), cao 16,0 cm. Lưu ý: khung ý chính trên slide này được chép từ slide 33 (thấu kính phân kỳ) và không áp dụng ở đây. Ý chính đúng là: ảnh của thấu kính thứ nhất là vật của thấu kính thứ hai, và độ phóng đại tổng là tích $m_1m_2$. Lỗi kinh điển: đo $s_2$ từ thấu kính $A$ thay vì từ thấu kính $B$.""", 3,
  why=(r"""Two-lens systems (microscope, telescope, combination problems) are a favourite final-exam question; they test the rule of slide 9 and the sign rules together.""",
       r"""Hệ hai thấu kính (kính hiển vi, kính thiên văn, bài toán ghép thấu kính) là câu hỏi ưa thích của bài thi cuối kỳ; nó kiểm tra đồng thời quy tắc ở slide 9 và các quy tắc dấu."""),
  ex=[E(r"""A 1.20 cm tall object is 50.0 cm to the left of a converging lens with $f_1=40.0$ cm. A second converging lens, $f_2=60.0$ cm, is 300.0 cm to the right of the first. Find the position and height of the final image. (cf. Young and Freedman 34.43)""",
        r"""Một vật cao 1,20 cm ở bên trái một thấu kính hội tụ $f_1=40{,}0$ cm, cách 50,0 cm. Một thấu kính hội tụ thứ hai, $f_2=60{,}0$ cm, đặt ở bên phải thấu kính thứ nhất 300,0 cm. Tìm vị trí và chiều cao của ảnh cuối cùng. (xem Young và Freedman 34.43)""",
        (r"""$150\ \text{cm}$ to the right of lens 2; $y''=+7.20\ \text{cm}$ (real, erect)""", r"""bên phải thấu kính 2 cách $150\ \text{cm}$; $y''=+7{,}20\ \text{cm}$ (ảnh thật, cùng chiều)"""),
        r"""Lens 1: $\frac1{s_1'}=\frac1{40.0}-\frac1{50.0}$, $s_1'=200$ cm, $m_1=-\frac{200}{50.0}=-4.00$, $y_1=-4.80$ cm. Lens 2: $s_2=300-200=100$ cm, $\frac1{s_2'}=\frac1{60.0}-\frac1{100}$, $s_2'=150$ cm, $m_2=-1.50$. Total $m=(-4.00)(-1.50)=+6.00$, $y''=6.00\times1.20=7.20$ cm: real, erect, 150 cm to the right of lens 2.""",
        r"""Thấu kính 1: $\frac1{s_1'}=\frac1{40{,}0}-\frac1{50{,}0}$, $s_1'=200$ cm, $m_1=-\frac{200}{50{,}0}=-4{,}00$, $y_1=-4{,}80$ cm. Thấu kính 2: $s_2=300-200=100$ cm, $\frac1{s_2'}=\frac1{60{,}0}-\frac1{100}$, $s_2'=150$ cm, $m_2=-1{,}50$. Tổng $m=(-4{,}00)(-1{,}50)=+6{,}00$, $y''=6{,}00\times1{,}20=7{,}20$ cm: ảnh thật, cùng chiều, ở bên phải thấu kính 2 cách 150 cm.""",
        chk=["rel(1/(1/40.0 - 1/50.0), 200)", "rel(1/(1/60.0 - 1/100.0), 150)", "rel((-200/50.0)*(-150/100.0)*1.20, 7.20)"]),
      E(r"""Two thin lenses with $|f|=12.0$ cm, the first diverging and the second converging, are 9.00 cm apart. An object 2.50 mm tall is 20.0 cm to the left of the diverging lens. Find the position, nature and height of the final image. (cf. Young and Freedman 34.45)""",
        r"""Hai thấu kính mỏng có $|f|=12{,}0$ cm, thấu kính thứ nhất phân kỳ và thứ hai hội tụ, đặt cách nhau 9,00 cm. Một vật cao 2,50 mm ở bên trái thấu kính phân kỳ 20,0 cm. Tìm vị trí, tính chất và chiều cao của ảnh cuối cùng. (xem Young và Freedman 34.45)""",
        (r"""$44.0\ \text{cm}$ right of the converging lens (53.0 cm from the first lens); real, inverted, $y''=-2.50\ \text{mm}$""", r"""bên phải thấu kính hội tụ cách $44{,}0\ \text{cm}$ (cách thấu kính thứ nhất 53,0 cm); ảnh thật, ngược chiều, $y''=-2{,}50\ \text{mm}$"""),
        r"""Lens 1 ($f_1=-12.0$ cm): $\frac1{s_1'}=\frac1{-12.0}-\frac1{20.0}$, $s_1'=-7.50$ cm (virtual, 7.50 cm left of lens 1), $m_1=-\frac{-7.50}{20.0}=+0.375$. Lens 2: its object is $9.00+7.50=16.5$ cm to its left, $s_2=16.5$ cm. $\frac1{s_2'}=\frac1{12.0}-\frac1{16.5}$, $s_2'=44.0$ cm, $m_2=-\frac{44.0}{16.5}=-2.67$. Total $m=0.375\times(-2.67)=-1.00$: real, inverted, $y''=-2.50$ mm, 44.0 cm right of lens 2, i.e. 53.0 cm from lens 1.""",
        r"""Thấu kính 1 ($f_1=-12{,}0$ cm): $\frac1{s_1'}=\frac1{-12{,}0}-\frac1{20{,}0}$, $s_1'=-7{,}50$ cm (ảnh ảo, bên trái thấu kính 1 cách 7,50 cm), $m_1=-\frac{-7{,}50}{20{,}0}=+0{,}375$. Thấu kính 2: vật của nó ở bên trái cách $9{,}00+7{,}50=16{,}5$ cm, $s_2=16{,}5$ cm. $\frac1{s_2'}=\frac1{12{,}0}-\frac1{16{,}5}$, $s_2'=44{,}0$ cm, $m_2=-\frac{44{,}0}{16{,}5}=-2{,}67$. Tổng $m=0{,}375\times(-2{,}67)=-1{,}00$: ảnh thật, ngược chiều, $y''=-2{,}50$ mm, ở bên phải thấu kính 2 cách 44,0 cm, tức là cách thấu kính 1 53,0 cm.""",
        chk=["rel(1/(1/(-12.0) - 1/20.0), -7.50)", "rel(1/(1/12.0 - 1/16.5), 44.0, 1e-2)", "rel((7.50/20.0)*(-44.0/16.5)*2.50, -2.50, 1e-2)", "rel(9.00 + 1/(1/12.0 - 1/16.5), 53.0, 1e-2)"])]),
]
