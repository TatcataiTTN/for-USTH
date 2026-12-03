# -*- coding: utf-8 -*-
"""Physics II, Lecture L10 (Optics deck "Interference", slides 1-30 of 30): superposition and coherent sources, path difference,
Young's two-slit experiment, intensity of the two-source pattern (phasors), thin films (phase shift on reflection, air wedges,
Newton's rings, anti-reflection coatings) and the Michelson interferometer."""
from lec_lib import S, E

LECTURE = dict(id="L10", pages=30,
    title=("Interference: coherent sources, Young's two slits, intensity, thin films, Michelson interferometer",
           "Giao thoa: nguồn kết hợp, thí nghiệm Young hai khe, cường độ, màng mỏng, giao thoa kế Michelson"),
    chapter="Chapter 10 · Interference (Optics part 3, slides 1–30 of 30) · Chương 10 · Giao thoa (Quang học phần 3, slide 1–30 trên 30)",
    books="Young and Freedman ch. 35 · Halliday ch. 35",
    intro=(r"""This lecture is §3 of the optics part, **interference**: two coherent waves overlap and produce a fixed pattern of bright and dark regions. Slides 1–4 give the overview of optics and the outline. Slides 5–9 (§3.1) are superposition, **coherent sources** and the path-difference conditions $r_2-r_1=m\lambda$ (constructive) and $r_2-r_1=(m+\frac12)\lambda$ (destructive). Slides 10–14 (§3.2) are **Young's two-slit experiment**, $d\sin\theta=m\lambda$ and $y_m=R\,m\lambda/d$, with a laser example and a radio-antenna example. Slides 15–19 (§3.3) are phasors and the **intensity** $I=I_0\cos^2\frac\Phi2$, the phase–path relation $\phi=\frac{2\pi}\lambda(r_2-r_1)$ and a directional-antenna example. Slides 20–27 (§3.4) are **thin films**: phase shift on reflection, three air-wedge examples, Newton's rings and anti-reflection coatings. Slide 28 (§3.5) is the **Michelson interferometer**; slides 29–30 are the summary and a closing picture.

Plan: first fix the one idea everything rests on (the path difference, counted in wavelengths, decides bright or dark); apply it to two slits; then compute the intensity between the fringes; then add the two new ingredients of thin films (the half-cycle phase shift at reflection and the wavelength $\lambda_0/n$ inside the film). Work the examples with the class. Homework: Young and Freedman ch. 35, problems 2, 3, 4, 6, 9, 11, 14, 17, 19, 26, 35 (the tutorial sheet of chapter 35); several exercises below are versions of them with new numbers.""",
           r"""Bài này là §3 của phần quang học, **giao thoa**: hai sóng kết hợp chồng lên nhau và tạo ra một hệ vân sáng tối cố định. Slide 1–4 là tổng quan về quang học và dàn bài. Slide 5–9 (§3.1) là nguyên lý chồng chất, **nguồn kết hợp** và điều kiện theo hiệu đường đi $r_2-r_1=m\lambda$ (tăng cường) và $r_2-r_1=(m+\frac12)\lambda$ (triệt tiêu). Slide 10–14 (§3.2) là **thí nghiệm Young hai khe**, $d\sin\theta=m\lambda$ và $y_m=R\,m\lambda/d$, với một ví dụ laser và một ví dụ ăng-ten vô tuyến. Slide 15–19 (§3.3) là vectơ quay (phasor) và **cường độ** $I=I_0\cos^2\frac\Phi2$, liên hệ giữa độ lệch pha và hiệu đường đi $\phi=\frac{2\pi}\lambda(r_2-r_1)$, và ví dụ ăng-ten định hướng. Slide 20–27 (§3.4) là **màng mỏng**: dịch pha khi phản xạ, ba ví dụ nêm, vân tròn Newton và lớp phủ chống phản xạ. Slide 28 (§3.5) là **giao thoa kế Michelson**; slide 29–30 là tóm tắt và một hình kết thúc.

Kế hoạch: trước hết nắm chắc ý tưởng duy nhất mà mọi thứ dựa vào (hiệu đường đi, đếm bằng số bước sóng, quyết định sáng hay tối); áp dụng cho hai khe; rồi tính cường độ giữa các vân; sau đó thêm hai yếu tố mới của màng mỏng (dịch pha nửa chu kỳ khi phản xạ và bước sóng $\lambda_0/n$ trong màng). Làm các ví dụ cùng cả lớp. Bài tập về nhà: Young và Freedman ch. 35, bài 2, 3, 4, 6, 9, 11, 14, 17, 19, 26, 35 (đề bài tập chương 35); nhiều bài tập dưới đây là các phiên bản của chúng với số liệu mới."""))

SLIDES = [
S(1, ("Fundamental Physics II: Optics", "Vật lý đại cương II: Quang học"),
  r"""Title page of the optics part of Fundamental Physics II. Today: **interference**, the first effect that can only be explained if light is a wave.""",
  r"""Trang bìa phần Quang học của môn Vật lý đại cương II. Hôm nay: **giao thoa**, hiện tượng đầu tiên chỉ giải thích được nếu ánh sáng là sóng.""", 1),

S(2, ("Three ways to treat light", "Ba cách mô tả ánh sáng"),
  r"""Reminder of the three levels of optics. **Geometric optics** (straight rays) works when every object is much larger than the wavelength: reflection, refraction, mirrors and lenses of the previous lectures. **Physical optics** treats light as an electromagnetic wave and explains interference, diffraction and polarization: this is where we are now. **Quantum optics** works at the atomic scale. Note: the slide writes that quantum optics treats light "as wave"; the correct statement is that it treats light as **photons**, quanta that show both particle-like and wave-like behaviour.""",
  r"""Nhắc lại ba cấp độ của quang học. **Quang hình học** (tia sáng thẳng) dùng được khi mọi vật lớn hơn nhiều so với bước sóng: phản xạ, khúc xạ, gương và thấu kính ở các bài trước. **Quang học sóng** coi ánh sáng là sóng điện từ và giải thích giao thoa, nhiễu xạ, phân cực: đây là phần ta học bây giờ. **Quang học lượng tử** làm việc ở thang nguyên tử. Lưu ý: slide viết quang học lượng tử coi ánh sáng "là sóng"; đúng ra là coi ánh sáng gồm các **photon**, những lượng tử vừa có tính hạt vừa có tính sóng.""", 1),

S(3, ("Contents: §3 Interference", "Nội dung: §3 Giao thoa"),
  r"""We are at §3, **interference**. The picture says it all: two waves in step add to a bigger wave, two waves half a cycle apart cancel; light from two slits overlaps and paints bright and dark bands on the screen. §4, diffraction, is the next lecture.""",
  r"""Ta đang ở §3, **giao thoa**. Hình vẽ nói lên tất cả: hai sóng cùng pha cộng lại thành sóng lớn hơn, hai sóng lệch nhau nửa chu kỳ thì triệt tiêu; ánh sáng từ hai khe chồng lên nhau và vẽ lên màn các dải sáng tối. §4, nhiễu xạ, là bài sau.""", 1),

S(4, ("Outline of §3 and the exercise list", "Dàn bài §3 và danh sách bài tập"),
  r"""The five parts: 3.1 interference and coherent sources, 3.2 two-source interference (Young), 3.3 intensity of the pattern, 3.4 thin films, 3.5 the Michelson interferometer. The exercise list is Young and Freedman (15th ed.) ch. 35, problems 2, 3, 4, 6, 9, 11, 14, 17, 19, 26, 35; it is the same list as the tutorial sheet of chapter 35.""",
  r"""Năm phần: 3.1 giao thoa và nguồn kết hợp, 3.2 giao thoa hai nguồn (Young), 3.3 cường độ của hệ vân, 3.4 màng mỏng, 3.5 giao thoa kế Michelson. Danh sách bài tập là Young và Freedman (bản 15) ch. 35, bài 2, 3, 4, 6, 9, 11, 14, 17, 19, 26, 35; đây cũng chính là đề bài tập chương 35.""", 1),

S(5, ("Principle of superposition", "Nguyên lý chồng chất"),
  r"""The **principle of superposition**: where waves overlap, the resultant displacement at each point and each instant is the **sum** of the displacements each wave would produce there alone. For water waves we add surface heights, for sound we add excess pressures, for light we add the electric fields $\vec E$ (as vectors). We add fields, never the intensities of coherent waves: that is the whole point of interference. The "exceptional cases" on the slide are nonlinear situations: very large amplitudes (shock waves, breaking water waves) or very intense laser light in special crystals.""",
  r"""**Nguyên lý chồng chất**: tại nơi các sóng gặp nhau, độ dời tổng hợp tại mỗi điểm và mỗi thời điểm bằng **tổng** các độ dời mà từng sóng gây ra tại đó nếu nó có mặt một mình. Với sóng nước ta cộng độ cao mặt nước, với âm ta cộng độ biến thiên áp suất, với ánh sáng ta cộng các điện trường $\vec E$ (theo vectơ). Ta cộng trường, không bao giờ cộng cường độ của các sóng kết hợp: đó chính là bản chất của giao thoa. Các "trường hợp ngoại lệ" trên slide là các tình huống phi tuyến: biên độ rất lớn (sóng xung kích, sóng nước bị vỡ) hoặc ánh sáng laser rất mạnh trong một số tinh thể đặc biệt.""", 2),

S(6, ("Two- and three-dimensional waves", "Sóng hai chiều và ba chiều"),
  r"""One source $S_1$ sends out circular (2D) or spherical (3D) wave fronts. Neighbouring crests are one wavelength $\lambda$ apart and move outwards at $v=f\lambda$. A sinusoidal wave has a single frequency, so in optics it means **monochromatic** light (one colour). The question in red is the subject of the next slide: what happens where the waves of two such sources overlap?""",
  r"""Một nguồn $S_1$ phát ra các mặt sóng tròn (2D) hoặc cầu (3D). Hai đỉnh sóng liên tiếp cách nhau một bước sóng $\lambda$ và lan ra ngoài với tốc độ $v=f\lambda$. Sóng hình sin chỉ có một tần số, nên trong quang học nó ứng với ánh sáng **đơn sắc** (một màu). Câu hỏi màu đỏ là nội dung của slide sau: điều gì xảy ra ở nơi sóng của hai nguồn như vậy chồng lên nhau?""", 2),

S(7, ("Interference of two coherent waves", "Giao thoa của hai sóng kết hợp"),
  r"""Two sources are **coherent** when they have the same frequency and a **constant** phase difference. Only then is the pattern of reinforcement and cancellation fixed in space, so that we can see it. In the figure $S_1$ (blue) and $S_2$ (green) send circular waves: at $a$ and $b$ crest meets crest (constructive interference, a maximum), at $c$ crest meets trough (destructive interference, a minimum). Two ordinary lamps are not coherent: each emits random bursts a few micrometres long (slide 22), so their phase difference changes randomly within about $10^{-14}$ s and the pattern washes out. In practice we make coherent sources by **splitting the light of one source** (two slits, two surfaces of a film, a beam splitter).""",
  r"""Hai nguồn là **nguồn kết hợp** khi chúng có cùng tần số và độ lệch pha **không đổi**. Chỉ khi đó các vùng tăng cường và triệt tiêu mới đứng yên trong không gian để ta quan sát được. Trên hình, $S_1$ (xanh dương) và $S_2$ (xanh lá) phát sóng tròn: tại $a$ và $b$ đỉnh gặp đỉnh (giao thoa tăng cường, cực đại), tại $c$ đỉnh gặp hõm (giao thoa triệt tiêu, cực tiểu). Hai bóng đèn thông thường không kết hợp: mỗi đèn phát ra các đoàn sóng ngẫu nhiên dài vài micromét (slide 22), nên độ lệch pha giữa chúng thay đổi ngẫu nhiên trong khoảng $10^{-14}$ s và hệ vân bị xóa nhòa. Trong thực tế ta tạo nguồn kết hợp bằng cách **tách ánh sáng của cùng một nguồn** (hai khe, hai mặt của một màng, một bản chia chùm).""", 3,
  why=(r"""No coherence, no stable pattern: this is the first condition to check in any interference question. Every interference device in this chapter (two slits, thin films, the Michelson interferometer) is a way of making two coherent waves from one.""",
       r"""Không kết hợp thì không có hệ vân ổn định: đây là điều kiện đầu tiên cần kiểm tra trong mọi câu hỏi giao thoa. Mọi dụng cụ giao thoa trong chương này (hai khe, màng mỏng, giao thoa kế Michelson) đều là cách tạo hai sóng kết hợp từ một sóng."""),
  ex=[E(r"""The two headlights of a car shine on the same white wall. Why do we see no interference fringes on the wall?""",
        r"""Hai đèn pha của một ô tô cùng chiếu lên một bức tường trắng. Vì sao ta không thấy vân giao thoa trên tường?""",
        (r"""The two lamps are not coherent sources.""", r"""Hai đèn không phải là nguồn kết hợp."""),
        r"""Interference fringes need a **constant** phase difference. Each headlight emits light in independent random bursts; the phase difference between the two lamps changes randomly in about $10^{-14}$ s, so any momentary pattern moves and averages out. On average the intensities simply add: $I=I_1+I_2$, a uniformly lit wall. (The two lamps also emit many wavelengths, which would blur fringes even further.)""",
        r"""Vân giao thoa cần độ lệch pha **không đổi**. Mỗi đèn phát ánh sáng thành các đoàn sóng ngẫu nhiên, độc lập; độ lệch pha giữa hai đèn thay đổi ngẫu nhiên trong khoảng $10^{-14}$ s, nên mọi hệ vân tức thời đều dịch chuyển và bị trung bình hóa. Tính trung bình, cường độ chỉ đơn giản cộng lại: $I=I_1+I_2$, bức tường sáng đều. (Hai đèn còn phát nhiều bước sóng, điều này càng làm nhòe vân.)""",
        chk=None)]),

S(8, ("Constructive and destructive interference: path difference", "Giao thoa tăng cường và triệt tiêu: hiệu đường đi"),
  r"""For two sources oscillating **in phase**, what decides the result at a point $P$ is the **path difference** $r_2-r_1$. Constructive: $r_2-r_1=m\lambda$ (crest meets crest); destructive: $r_2-r_1=(m+\frac12)\lambda$ (crest meets trough), $m=0,\pm1,\pm2,\dots$

Left figure: $r_1=7\lambda$, $r_2=9\lambda$, so $r_2-r_1=2\lambda$, $m=2$, constructive at $b$. Right figure: $r_1=9.75\lambda$, $r_2=7.25\lambda$, so $r_2-r_1=-2.50\lambda=(-3+\frac12)\lambda$, destructive at $c$. Only the difference counts, not the distances themselves. Note: both conditions assume in-phase sources (true for all examples of this lecture); if the sources had a half-cycle phase difference, the two conditions would swap.""",
  r"""Với hai nguồn dao động **cùng pha**, điều quyết định kết quả tại điểm $P$ là **hiệu đường đi** $r_2-r_1$. Tăng cường: $r_2-r_1=m\lambda$ (đỉnh gặp đỉnh); triệt tiêu: $r_2-r_1=(m+\frac12)\lambda$ (đỉnh gặp hõm), $m=0,\pm1,\pm2,\dots$

Hình trái: $r_1=7\lambda$, $r_2=9\lambda$, nên $r_2-r_1=2\lambda$, $m=2$, tăng cường tại $b$. Hình phải: $r_1=9.75\lambda$, $r_2=7.25\lambda$, nên $r_2-r_1=-2.50\lambda=(-3+\frac12)\lambda$, triệt tiêu tại $c$. Chỉ hiệu số quan trọng, không phải bản thân các khoảng cách. Lưu ý: cả hai điều kiện giả thiết hai nguồn cùng pha (đúng với mọi ví dụ trong bài); nếu hai nguồn lệch pha nửa chu kỳ thì hai điều kiện đổi chỗ cho nhau.""", 3,
  why=(r"""These two conditions are the root of every formula of the chapter (two slits, films, Michelson) and of the gratings in the next chapter. The usual error is to forget that they assume in-phase sources.""",
       r"""Hai điều kiện này là gốc của mọi công thức trong chương (hai khe, màng mỏng, Michelson) và của cách tử ở chương sau. Lỗi thường gặp là quên rằng chúng giả thiết hai nguồn cùng pha."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 2) Two radio antennas A and B radiate in phase; B is $150$ m east of A. Point Q lies on the line AB, $50$ m east of B. The wavelength can be varied. (a) What is the longest wavelength giving destructive interference at Q? (b) The longest giving constructive interference?""",
        r"""(xem Young và Freedman ch. 35, bài 2) Hai ăng-ten vô tuyến A và B phát cùng pha; B ở cách A $150$ m về phía đông. Điểm Q nằm trên đường thẳng AB, cách B $50$ m về phía đông. Bước sóng có thể thay đổi. (a) Bước sóng dài nhất cho giao thoa triệt tiêu tại Q là bao nhiêu? (b) Bước sóng dài nhất cho giao thoa tăng cường?""",
        r"""(a) $\lambda=300$ m; (b) $\lambda=150$ m""",
        r"""Path difference at Q: $r_A-r_B=200-50=150$ m (for any point on the line beyond B it equals the separation).
(a) Destructive: $150=(m+\frac12)\lambda$; the longest $\lambda$ is for $m=0$: $\lambda=2(150)=300$ m.
(b) Constructive: $150=m\lambda$; $m=0$ would need zero path difference, so take $m=1$: $\lambda=150$ m.""",
        r"""Hiệu đường đi tại Q: $r_A-r_B=200-50=150$ m (với mọi điểm trên đường thẳng phía sau B, nó bằng khoảng cách hai nguồn).
(a) Triệt tiêu: $150=(m+\frac12)\lambda$; $\lambda$ dài nhất ứng với $m=0$: $\lambda=2(150)=300$ m.
(b) Tăng cường: $150=m\lambda$; $m=0$ đòi hỏi hiệu đường đi bằng không, nên lấy $m=1$: $\lambda=150$ m.""",
        chk=["rel(2*(200 - 50), 300)", "rel((200 - 50)/1, 150)"]),
      E(r"""(cf. Young and Freedman ch. 35, problem 3) Two loudspeakers A and B emit sound in phase with wavelength $0.80$ m. A listener stands $8.0$ m directly in front of A; B is $6.0$ m from A, along a line perpendicular to the line from A to the listener. (a) What is the path difference at the listener? (b) Constructive, destructive or in between? (c) With $v=340$ m/s, what is the lowest frequency giving constructive interference there?""",
        r"""(xem Young và Freedman ch. 35, bài 3) Hai loa A và B phát âm cùng pha với bước sóng $0.80$ m. Một người nghe đứng ngay trước loa A, cách A $8.0$ m; loa B cách A $6.0$ m theo phương vuông góc với đường nối A và người nghe. (a) Hiệu đường đi tại người nghe là bao nhiêu? (b) Tăng cường, triệt tiêu hay ở giữa? (c) Với $v=340$ m/s, tần số thấp nhất cho giao thoa tăng cường tại đó là bao nhiêu?""",
        (r"""(a) $2.0$ m; (b) destructive ($2.5\lambda$); (c) $170$ Hz""", r"""(a) $2.0$ m; (b) triệt tiêu ($2.5\lambda$); (c) $170$ Hz"""),
        r"""(a) Distance from B: $\sqrt{8.0^2+6.0^2}=10.0$ m, so $r_B-r_A=10.0-8.0=2.0$ m.
(b) $2.0/0.80=2.5$: a half-integer number of wavelengths, destructive.
(c) Constructive needs $2.0=m\lambda$ with $m\ge1$; the lowest frequency is the longest wavelength, $\lambda=2.0$ m: $f=v/\lambda=340/2.0=170$ Hz.""",
        r"""(a) Khoảng cách từ B: $\sqrt{8.0^2+6.0^2}=10.0$ m, nên $r_B-r_A=10.0-8.0=2.0$ m.
(b) $2.0/0.80=2.5$: một số bán nguyên lần bước sóng, triệt tiêu.
(c) Tăng cường cần $2.0=m\lambda$ với $m\ge1$; tần số thấp nhất ứng với bước sóng dài nhất $\lambda=2.0$ m: $f=v/\lambda=340/2.0=170$ Hz.""",
        chk=["rel(sqrt(8.0**2 + 6.0**2) - 8.0, 2.0)", "close((sqrt(8.0**2 + 6.0**2) - 8.0)/0.80, 2.5)", "rel(340/2.0, 170)"])]),

S(9, ("Antinodal curves and nodal curves", "Đường cực đại và đường cực tiểu"),
  r"""Join all points with the same path difference. The **antinodal curves** (red) are where $r_2-r_1=m\lambda$: constructive interference everywhere along them. Between them lie the **nodal curves**, where $r_2-r_1=(m+\frac12)\lambda$: destructive. Each curve is a **hyperbola** with foci $S_1$ and $S_2$, because a hyperbola is exactly the set of points with a fixed difference of distances to two foci. The label $m$ counts by how many wavelengths the two paths differ: $m=0$ is the perpendicular bisector of $S_1S_2$ (here the $x$ axis), and $m=\pm1,\pm2,\pm3$ fan out on both sides. Since $|r_2-r_1|$ can never exceed the source separation $d$, the number of curves is limited: $|m|\le d/\lambda$.""",
  r"""Nối mọi điểm có cùng hiệu đường đi. Các **đường cực đại** (đường bụng, màu đỏ) là nơi $r_2-r_1=m\lambda$: giao thoa tăng cường trên toàn đường. Xen giữa chúng là các **đường cực tiểu** (đường nút), nơi $r_2-r_1=(m+\frac12)\lambda$: triệt tiêu. Mỗi đường là một **hypebol** có hai tiêu điểm $S_1$ và $S_2$, vì hypebol chính là tập hợp các điểm có hiệu khoảng cách tới hai tiêu điểm không đổi. Nhãn $m$ cho biết hai đường đi chênh nhau bao nhiêu bước sóng: $m=0$ là đường trung trực của $S_1S_2$ (ở đây là trục $x$), còn $m=\pm1,\pm2,\pm3$ tỏa ra hai bên. Vì $|r_2-r_1|$ không bao giờ vượt quá khoảng cách hai nguồn $d$, số đường bị giới hạn: $|m|\le d/\lambda$.""", 2,
  ex=[E(r"""Two in-phase sources are $d=3.2\lambda$ apart. How many antinodal curves and how many nodal curves cross the segment $S_1S_2$?""",
        r"""Hai nguồn cùng pha cách nhau $d=3.2\lambda$. Có bao nhiêu đường cực đại và bao nhiêu đường cực tiểu cắt đoạn $S_1S_2$?""",
        (r"""$7$ antinodal curves, $6$ nodal curves""", r"""$7$ đường cực đại, $6$ đường cực tiểu"""),
        r"""On the segment the path difference runs from $-d$ to $+d$, i.e. from $-3.2\lambda$ to $3.2\lambda$.
Antinodal: $|m|\lambda<3.2\lambda$, so $m=0,\pm1,\pm2,\pm3$: $7$ curves.
Nodal: $|m+\frac12|<3.2$, so $m+\frac12=\pm0.5,\pm1.5,\pm2.5$: $6$ curves.""",
        r"""Trên đoạn thẳng, hiệu đường đi chạy từ $-d$ đến $+d$, tức từ $-3.2\lambda$ đến $3.2\lambda$.
Cực đại: $|m|\lambda<3.2\lambda$, nên $m=0,\pm1,\pm2,\pm3$: $7$ đường.
Cực tiểu: $|m+\frac12|<3.2$, nên $m+\frac12=\pm0.5,\pm1.5,\pm2.5$: $6$ đường.""",
        chk=["len([q for q in range(-10, 11) if abs(q) < 3.2]) == 7", "len([q for q in range(-10, 11) if abs(q + 0.5) < 3.2]) == 6"])]),

S(10, ("Young's experiment: the set-up", "Thí nghiệm Young: bố trí"),
  r"""**Young's experiment** (1801) was the first convincing proof that light is a wave. Monochromatic light falls on a narrow slit $S_0$. The cylindrical wave fronts from $S_0$ reach two slits $S_1$ and $S_2$, which are equidistant from $S_0$, so they receive the same wave **in phase**: $S_1$ and $S_2$ are two coherent sources made from one. Their waves overlap and the screen shows equally spaced **bright bands** (waves arrive in phase) and **dark bands** (waves arrive half a cycle out of phase). Remember the trick: coherent sources are obtained by splitting one wave.""",
  r"""**Thí nghiệm Young** (1801) là bằng chứng thuyết phục đầu tiên rằng ánh sáng là sóng. Ánh sáng đơn sắc chiếu vào một khe hẹp $S_0$. Các mặt sóng trụ từ $S_0$ tới hai khe $S_1$ và $S_2$ cách đều $S_0$, nên hai khe nhận cùng một sóng **cùng pha**: $S_1$ và $S_2$ là hai nguồn kết hợp tạo ra từ một nguồn. Sóng của chúng chồng lên nhau và trên màn xuất hiện các **dải sáng** cách đều (sóng tới cùng pha) và **dải tối** (sóng tới lệch pha nửa chu kỳ). Hãy nhớ mẹo này: nguồn kết hợp có được bằng cách tách một sóng làm hai.""", 2),

S(11, ("Young's experiment: the path difference $d\\sin\\theta$", "Thí nghiệm Young: hiệu đường đi $d\\sin\\theta$"),
  r"""Notation: $d$ the slit separation, $R$ the distance from slits to screen, $r_1$ and $r_2$ the paths to the point $P$, $\theta$ the angle between the line to $P$ and the **normal** to the plane of the slits. When $R\gg d$ (typically $R\sim1$ m, $d\sim0.1$ mm) the two rays are practically parallel (right figure); dropping a perpendicular from $S_1$ onto ray 2 cuts off the extra length
$$r_2-r_1=d\sin\theta.$$
This one formula carries the whole section. Warning: $\theta$ is measured from the central line, not from the screen.""",
  r"""Ký hiệu: $d$ là khoảng cách hai khe, $R$ là khoảng cách từ hai khe tới màn, $r_1$ và $r_2$ là đường đi tới điểm $P$, $\theta$ là góc giữa đường tới $P$ và **pháp tuyến** của mặt phẳng hai khe. Khi $R\gg d$ (thường $R\sim1$ m, $d\sim0.1$ mm) hai tia gần như song song (hình phải); hạ đường vuông góc từ $S_1$ xuống tia 2 ta cắt ra phần dài thêm
$$r_2-r_1=d\sin\theta.$$
Công thức duy nhất này là xương sống của cả mục. Cảnh báo: $\theta$ đo từ đường trung tâm, không phải từ màn.""", 3,
  why=(r"""Used in every two-slit problem, and again for diffraction gratings in the next chapter ($d\sin\theta=m\lambda$ is the grating equation).""",
       r"""Dùng trong mọi bài toán hai khe, và lại xuất hiện với cách tử nhiễu xạ ở chương sau ($d\sin\theta=m\lambda$ cũng là phương trình cách tử)."""),
  ex=[]),

S(12, ("Young's experiment: bright and dark fringes", "Thí nghiệm Young: vân sáng và vân tối"),
  r"""Bright fringes: $d\sin\theta=m\lambda$; dark fringes: $d\sin\theta=(m+\frac12)\lambda$, with $m=0,\pm1,\pm2,\dots$ On the screen $y=R\tan\theta$, and for small angles $\tan\theta\approx\sin\theta$, so
$$y_m=R\frac{m\lambda}d\ \ (\text{bright}),\qquad y_{m+1/2}=R\frac{(m+\frac12)\lambda}d\ \ (\text{dark}).$$
The photograph on the right shows the result: equally spaced fringes with a bright fringe ($m=0$) at the centre; the **fringe spacing** (bright to bright, or dark to dark) is $\Delta y=\frac{R\lambda}d$. Classic traps: the first dark fringe is $m=0$ in the dark formula, at $y=\frac{R\lambda}{2d}$; convert mm and nm to metres; and the small-angle formula fails for large $m$ (then use $\sin\theta=m\lambda/d$ and $y=R\tan\theta$).""",
  r"""Vân sáng: $d\sin\theta=m\lambda$; vân tối: $d\sin\theta=(m+\frac12)\lambda$, với $m=0,\pm1,\pm2,\dots$ Trên màn $y=R\tan\theta$, và với góc nhỏ $\tan\theta\approx\sin\theta$, nên
$$y_m=R\frac{m\lambda}d\ \ (\text{sáng}),\qquad y_{m+1/2}=R\frac{(m+\frac12)\lambda}d\ \ (\text{tối}).$$
Ảnh chụp bên phải cho thấy kết quả: các vân cách đều với vân sáng ($m=0$) ở chính giữa; **khoảng vân** (từ vân sáng tới vân sáng, hoặc vân tối tới vân tối) là $\Delta y=\frac{R\lambda}d$. Bẫy kinh điển: vân tối thứ nhất ứng với $m=0$ trong công thức vân tối, ở $y=\frac{R\lambda}{2d}$; đổi mm và nm ra mét; và công thức góc nhỏ sai khi $m$ lớn (khi đó dùng $\sin\theta=m\lambda/d$ và $y=R\tan\theta$).""", 3,
  why=(r"""The most frequent question of the optics part in exams: fringe positions, fringe spacing, or the wavelength or slit separation from measured fringes.""",
       r"""Dạng câu hỏi thường gặp nhất của phần quang học trong đề thi: vị trí vân, khoảng vân, hoặc tìm bước sóng hay khoảng cách hai khe từ số đo vân."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 9) Two slits $0.300$ mm apart are $1.20$ m from a screen and lit with coherent light of $550$ nm. (a) What is the distance between the second and third dark fringes (on the same side of the centre)? (b) How far from the centre is the second dark fringe?""",
        r"""(xem Young và Freedman ch. 35, bài 9) Hai khe cách nhau $0.300$ mm, đặt cách màn $1.20$ m, được chiếu ánh sáng kết hợp $550$ nm. (a) Khoảng cách giữa vân tối thứ hai và thứ ba (cùng một phía của tâm) là bao nhiêu? (b) Vân tối thứ hai cách tâm bao xa?""",
        r"""(a) $2.20$ mm; (b) $3.30$ mm""",
        r"""(a) Adjacent dark fringes are one fringe spacing apart: $\Delta y=\frac{R\lambda}d=\frac{(1.20)(550\times10^{-9})}{0.300\times10^{-3}}=2.20\times10^{-3}$ m $=2.20$ mm.
(b) The first dark fringe is $m=0$, so the second is $m=1$: $y=R\frac{(1+\frac12)\lambda}d=1.5\,\Delta y=3.30$ mm. (Using $m=2$ here is the classic off-by-one mistake.)""",
        r"""(a) Hai vân tối liên tiếp cách nhau một khoảng vân: $\Delta y=\frac{R\lambda}d=\frac{(1.20)(550\times10^{-9})}{0.300\times10^{-3}}=2.20\times10^{-3}$ m $=2.20$ mm.
(b) Vân tối thứ nhất là $m=0$, nên vân tối thứ hai là $m=1$: $y=R\frac{(1+\frac12)\lambda}d=1.5\,\Delta y=3.30$ mm. (Dùng $m=2$ ở đây là lỗi lệch chỉ số kinh điển.)""",
        chk=["rel(1.20*550e-9/0.300e-3, 2.20e-3)", "rel(1.5*1.20*550e-9/0.300e-3, 3.30e-3)"])]),

S(13, ("Example 3.1: two-slit interference", "Ví dụ 3.1: giao thoa hai khe"),
  r"""Worked example. Data: $d=0.200$ mm, $R=1.00$ m, the $m=3$ bright fringe is at $y_3=9.49$ mm from the central fringe. From $y_m=R\,m\lambda/d$:
$$\lambda=\frac{y_md}{mR}=\frac{(9.49\times10^{-3})(0.200\times10^{-3})}{3\times1.00}=6.33\times10^{-7}\ \text{m}=633\ \text{nm},$$
the red line of the helium-neon laser. Check the small-angle assumption: $\theta\approx y/R=9.49\times10^{-3}$ rad $\approx0.54^\circ$, so it is excellent. Note that $m=3$ is the third bright fringe counted **from the central one**, which is $m=0$.""",
  r"""Ví dụ giải mẫu. Dữ kiện: $d=0.200$ mm, $R=1.00$ m, vân sáng $m=3$ cách vân trung tâm $y_3=9.49$ mm. Từ $y_m=R\,m\lambda/d$:
$$\lambda=\frac{y_md}{mR}=\frac{(9.49\times10^{-3})(0.200\times10^{-3})}{3\times1.00}=6.33\times10^{-7}\ \text{m}=633\ \text{nm},$$
là vạch đỏ của laser heli-neon. Kiểm tra giả thiết góc nhỏ: $\theta\approx y/R=9.49\times10^{-3}$ rad $\approx0.54^\circ$, nên rất tốt. Lưu ý $m=3$ là vân sáng thứ ba đếm **từ vân trung tâm**, vân trung tâm là $m=0$.""", 3,
  why=(r"""A typical exam problem; the inverse forms (finding $\lambda$, $d$ or $R$ from fringe data) are all one line from $y_m=R\,m\lambda/d$.""",
       r"""Bài thi điển hình; các dạng ngược (tìm $\lambda$, $d$ hay $R$ từ số liệu vân) đều chỉ cách $y_m=R\,m\lambda/d$ một dòng biến đổi."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 6) Coherent light of $600$ nm falls on two narrow slits. On a screen $1.50$ m away, adjacent bright fringes near the centre are $2.25$ cm apart. What is the slit separation?""",
        r"""(xem Young và Freedman ch. 35, bài 6) Ánh sáng kết hợp $600$ nm chiếu vào hai khe hẹp. Trên màn cách $1.50$ m, hai vân sáng liên tiếp gần tâm cách nhau $2.25$ cm. Khoảng cách hai khe là bao nhiêu?""",
        r"""$d=4.00\times10^{-5}$ m $=40.0\ \mu\text{m}$""",
        r"""Near the centre $\Delta y=\frac{R\lambda}d$, so $d=\frac{R\lambda}{\Delta y}=\frac{(1.50)(600\times10^{-9})}{0.0225}=4.00\times10^{-5}$ m.""",
        r"""Gần tâm $\Delta y=\frac{R\lambda}d$, nên $d=\frac{R\lambda}{\Delta y}=\frac{(1.50)(600\times10^{-9})}{0.0225}=4.00\times10^{-5}$ m.""",
        chk="rel(1.50*600e-9/0.0225, 4.00e-5)"),
      E(r"""(cf. Young and Freedman ch. 35, problem 14) Coherent light containing $650$ nm (red) and $450$ nm (blue) passes through two slits $0.250$ mm apart; the screen is $3.00$ m away. How far apart on the screen are the first-order ($m=1$) bright fringes of the two colours?""",
        r"""(xem Young và Freedman ch. 35, bài 14) Ánh sáng kết hợp gồm hai bước sóng $650$ nm (đỏ) và $450$ nm (lam) đi qua hai khe cách nhau $0.250$ mm; màn đặt cách $3.00$ m. Hai vân sáng bậc một ($m=1$) của hai màu cách nhau bao xa trên màn?""",
        r"""$2.40$ mm""",
        r"""$y_1=\frac{R\lambda}d$ for each colour, so $\Delta y=\frac{R(\lambda_{\text{red}}-\lambda_{\text{blue}})}d=\frac{(3.00)(200\times10^{-9})}{0.250\times10^{-3}}=2.40\times10^{-3}$ m. The red fringe is the farther one: longer wavelength, wider fringes.""",
        r"""$y_1=\frac{R\lambda}d$ với mỗi màu, nên $\Delta y=\frac{R(\lambda_{\text{đỏ}}-\lambda_{\text{lam}})}d=\frac{(3.00)(200\times10^{-9})}{0.250\times10^{-3}}=2.40\times10^{-3}$ m. Vân đỏ ở xa hơn: bước sóng dài hơn thì vân rộng hơn.""",
        chk="rel(3.00*(650e-9 - 450e-9)/0.250e-3, 2.40e-3)")]),

S(14, ("Example 3.2: broadcast pattern of a radio station", "Ví dụ 3.2: giản đồ phát sóng của đài phát thanh"),
  r"""The same physics with radio waves. Wavelength: $\lambda=\frac cf=\frac{3\times10^8}{1500\times10^3}=200$ m. Far away ($\gg400$ m) the two antennas act like two slits and the intensity is greatest where $d\sin\theta=m\lambda$:
$$\sin\theta=\frac{m(200)}{400}=\frac m2\le1.$$
So only $m=0,\pm1,\pm2$ are possible: $\theta=0,\pm30^\circ,\pm90^\circ$. Here $\theta$ is measured from the perpendicular bisector of the antennas (the $m=0$ arrow), so $\pm90^\circ$ is along the line joining them. Lesson: $|\sin\theta|\le1$ limits the number of maxima to $|m|\le d/\lambda$. The station is not heard at the minima, $\sin\theta=(m+\frac12)\frac12=\pm\frac14,\pm\frac34$, i.e. $\theta=\pm14.5^\circ$ and $\pm48.6^\circ$.""",
  r"""Cùng một hiện tượng vật lý với sóng vô tuyến. Bước sóng: $\lambda=\frac cf=\frac{3\times10^8}{1500\times10^3}=200$ m. Ở rất xa ($\gg400$ m) hai ăng-ten hoạt động như hai khe và cường độ lớn nhất khi $d\sin\theta=m\lambda$:
$$\sin\theta=\frac{m(200)}{400}=\frac m2\le1.$$
Vậy chỉ có $m=0,\pm1,\pm2$: $\theta=0,\pm30^\circ,\pm90^\circ$. Ở đây $\theta$ đo từ đường trung trực của hai ăng-ten (mũi tên $m=0$), nên $\pm90^\circ$ là dọc theo đường nối hai ăng-ten. Bài học: $|\sin\theta|\le1$ giới hạn số cực đại ở $|m|\le d/\lambda$. Tại các cực tiểu không nghe được đài, $\sin\theta=(m+\frac12)\frac12=\pm\frac14,\pm\frac34$, tức $\theta=\pm14.5^\circ$ và $\pm48.6^\circ$.""", 3,
  why=(r"""Shows the limit $|m|\le d/\lambda$ that answers every "how many fringes" question, and that interference is not only an optical effect.""",
       r"""Cho thấy giới hạn $|m|\le d/\lambda$, chìa khóa của mọi câu hỏi "có bao nhiêu vân", và cho thấy giao thoa không chỉ là hiện tượng quang học."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 11) Two narrow slits $0.0100$ mm apart are lit by a laser of $620$ nm. (a) On a very large distant screen, how many bright fringes are there in total (central one included)? (b) At what angle is the outermost bright fringe?""",
        r"""(xem Young và Freedman ch. 35, bài 11) Hai khe hẹp cách nhau $0.0100$ mm được chiếu bằng laser $620$ nm. (a) Trên một màn rất lớn ở xa, có tổng cộng bao nhiêu vân sáng (kể cả vân trung tâm)? (b) Vân sáng ngoài cùng nằm ở góc nào?""",
        (r"""(a) $33$ bright fringes; (b) $\theta=82.7^\circ$""", r"""(a) $33$ vân sáng; (b) $\theta=82.7^\circ$"""),
        r"""(a) $|\sin\theta|=\frac{|m|\lambda}d\le1$ gives $|m|\le\frac d\lambda=\frac{1.00\times10^{-5}}{6.20\times10^{-7}}=16.1$, so $m=-16,\dots,16$: $2(16)+1=33$ fringes.
(b) $\sin\theta=\frac{16(620\times10^{-9})}{1.00\times10^{-5}}=0.992$, $\theta=82.7^\circ$. No need to compute all the angles.""",
        r"""(a) $|\sin\theta|=\frac{|m|\lambda}d\le1$ cho $|m|\le\frac d\lambda=\frac{1.00\times10^{-5}}{6.20\times10^{-7}}=16.1$, nên $m=-16,\dots,16$: $2(16)+1=33$ vân.
(b) $\sin\theta=\frac{16(620\times10^{-9})}{1.00\times10^{-5}}=0.992$, $\theta=82.7^\circ$. Không cần tính tất cả các góc.""",
        chk=["floor(0.0100e-3/620e-9) == 16", "2*16 + 1 == 33", "rel(asin(16*620e-9/0.0100e-3)*180/pi, 82.7, 1e-3)"]),
      E(r"""Two identical vertical antennas $450$ m apart oscillate in phase at $1.00$ MHz. Far away, in which directions (measured from the perpendicular bisector) is the intensity greatest, and in which is it zero?""",
        r"""Hai ăng-ten thẳng đứng giống nhau cách nhau $450$ m dao động cùng pha ở tần số $1.00$ MHz. Ở rất xa, theo những hướng nào (đo từ đường trung trực) cường độ lớn nhất, và theo hướng nào cường độ bằng không?""",
        (r"""Maxima: $\theta=0,\pm41.8^\circ$; zeros: $\theta=\pm19.5^\circ,\pm90^\circ$""", r"""Cực đại: $\theta=0,\pm41.8^\circ$; cường độ bằng không: $\theta=\pm19.5^\circ,\pm90^\circ$"""),
        r"""$\lambda=\frac cf=\frac{3.00\times10^8}{1.00\times10^6}=300$ m, so $\frac\lambda d=\frac23$.
Maxima: $\sin\theta=\frac{2m}3$; only $m=0,\pm1$ fit: $\theta=0$ and $\pm\arcsin\frac23=\pm41.8^\circ$.
Zeros: $\sin\theta=\frac23(m+\frac12)=\pm\frac13,\pm1$: $\theta=\pm19.5^\circ$ and $\pm90^\circ$ (along the line of the antennas).""",
        r"""$\lambda=\frac cf=\frac{3.00\times10^8}{1.00\times10^6}=300$ m, nên $\frac\lambda d=\frac23$.
Cực đại: $\sin\theta=\frac{2m}3$; chỉ $m=0,\pm1$ thỏa mãn: $\theta=0$ và $\pm\arcsin\frac23=\pm41.8^\circ$.
Cực tiểu: $\sin\theta=\frac23(m+\frac12)=\pm\frac13,\pm1$: $\theta=\pm19.5^\circ$ và $\pm90^\circ$ (dọc theo đường nối hai ăng-ten).""",
        chk=["rel(3.00e8/1.00e6, 300)", "rel(asin(Rational(2, 3))*180/pi, 41.8, 1e-2)", "rel(asin(Rational(1, 3))*180/pi, 19.5, 1e-2)", "close(Rational(2, 3)*Rational(3, 2), 1)"])]),

S(15, ("Amplitude in two-source interference: phasors", "Biên độ trong giao thoa hai nguồn: vectơ quay"),
  r"""Now the brightness between the fringes. At $P$ each slit gives a field of the same amplitude $E$ and the same polarization, with phase difference $\Phi$: $E_1=E\cos(\omega t+\Phi)$, $E_2=E\cos\omega t$. Represent each by a **phasor**, an arrow of length $E$ rotating counterclockwise at $\omega$; the actual field is its projection on the horizontal axis. Adding the arrows tip to tail gives a triangle in which the angle between the two sides of length $E$ is $\pi-\Phi$, so the law of cosines gives
$$E_P^2=E^2+E^2-2E^2\cos(\pi-\Phi)=2E^2(1+\cos\Phi)=4E^2\cos^2\frac\Phi2,\qquad E_P=2E\left|\cos\frac\Phi2\right|.$$
Limits: in phase ($\Phi=0$) $E_P=2E$; half a cycle out of phase ($\Phi=\pi$) $E_P=0$; in between $0\le E_P\le2E$. Note: the slide calls $E_1(t)$ and $E_2(t)$ "amplitudes"; they are the instantaneous fields, the amplitude of each is the constant $E$.""",
  r"""Bây giờ là độ sáng giữa các vân. Tại $P$ mỗi khe tạo ra một điện trường cùng biên độ $E$, cùng phân cực, lệch pha $\Phi$: $E_1=E\cos(\omega t+\Phi)$, $E_2=E\cos\omega t$. Biểu diễn mỗi trường bằng một **vectơ quay** (phasor), mũi tên dài $E$ quay ngược chiều kim đồng hồ với tốc độ góc $\omega$; trường thực là hình chiếu của nó lên trục ngang. Cộng hai mũi tên nối đuôi nhau ta được một tam giác trong đó góc giữa hai cạnh dài $E$ là $\pi-\Phi$, nên định lý hàm cos cho
$$E_P^2=E^2+E^2-2E^2\cos(\pi-\Phi)=2E^2(1+\cos\Phi)=4E^2\cos^2\frac\Phi2,\qquad E_P=2E\left|\cos\frac\Phi2\right|.$$
Các giới hạn: cùng pha ($\Phi=0$) $E_P=2E$; lệch pha nửa chu kỳ ($\Phi=\pi$) $E_P=0$; ở giữa $0\le E_P\le2E$. Lưu ý: slide gọi $E_1(t)$ và $E_2(t)$ là "biên độ"; thực ra đó là các trường tức thời, biên độ của mỗi trường là hằng số $E$.""", 2,
  ex=[E(r"""Two coherent waves with the same polarization each have amplitude $5.0$ V/m at a point, and their phase difference there is $120^\circ$. What is the amplitude of the resultant field?""",
        r"""Hai sóng kết hợp cùng phân cực, mỗi sóng có biên độ $5.0$ V/m tại một điểm, và độ lệch pha giữa chúng ở đó là $120^\circ$. Biên độ của trường tổng hợp là bao nhiêu?""",
        r"""$E_P=5.0$ V/m""",
        r"""$E_P=2E\left|\cos\frac\Phi2\right|=2(5.0)\cos60^\circ=5.0$ V/m. Check with the law of cosines: the angle in the triangle is $180^\circ-120^\circ=60^\circ$, $E_P^2=25+25-2(25)\cos60^\circ=25$, $E_P=5.0$ V/m. The three phasors form an equilateral triangle.""",
        r"""$E_P=2E\left|\cos\frac\Phi2\right|=2(5.0)\cos60^\circ=5.0$ V/m. Kiểm tra bằng định lý hàm cos: góc trong tam giác là $180^\circ-120^\circ=60^\circ$, $E_P^2=25+25-2(25)\cos60^\circ=25$, $E_P=5.0$ V/m. Ba vectơ tạo thành một tam giác đều.""",
        chk=["rel(2*5.0*abs(cos(120*pi/360)), 5.0)", "rel(sqrt(2*5.0**2 - 2*5.0**2*cos(pi - 120*pi/180)), 5.0)"])]),

S(16, ("Intensity in two-source interference", "Cường độ trong giao thoa hai nguồn"),
  r"""Intensity is proportional to the square of the amplitude: $I_P=\frac{E_P^2}{2\mu_0c}=\frac12\sqrt{\frac{\epsilon_0}{\mu_0}}E_P^2=\frac12\epsilon_0cE_P^2$ (the three forms are equal because $\frac1{\mu_0c}=\epsilon_0c$). Substituting $E_P^2=4E^2\cos^2\frac\Phi2$:
$$I_P=2\epsilon_0cE^2\cos^2\frac\Phi2=I_0\cos^2\frac\Phi2,\qquad I_0=4I_S,\ \ I_S=\tfrac12\epsilon_0cE^2.$$
Remarks: at a maximum the intensity is **four** times that of one source (not two: amplitudes add, not intensities); at a minimum it is zero; the average over the pattern is $\frac{I_0}2=2I_S$, exactly the sum of the two sources. Energy is not created or destroyed, only **redistributed** from the dark to the bright fringes. Careful with notation: here $I_0$ is the **maximum** intensity; some books (and our module page) write $I=4I_0\cos^2\frac\Phi2$ with $I_0$ for one source.""",
  r"""Cường độ tỉ lệ với bình phương biên độ: $I_P=\frac{E_P^2}{2\mu_0c}=\frac12\sqrt{\frac{\epsilon_0}{\mu_0}}E_P^2=\frac12\epsilon_0cE_P^2$ (ba dạng bằng nhau vì $\frac1{\mu_0c}=\epsilon_0c$). Thay $E_P^2=4E^2\cos^2\frac\Phi2$:
$$I_P=2\epsilon_0cE^2\cos^2\frac\Phi2=I_0\cos^2\frac\Phi2,\qquad I_0=4I_S,\ \ I_S=\tfrac12\epsilon_0cE^2.$$
Nhận xét: tại cực đại cường độ gấp **bốn** lần của một nguồn (không phải hai: biên độ cộng lại, không phải cường độ); tại cực tiểu bằng không; trung bình trên cả hệ vân là $\frac{I_0}2=2I_S$, đúng bằng tổng của hai nguồn. Năng lượng không tự sinh ra hay mất đi, chỉ được **phân bố lại** từ vân tối sang vân sáng. Cẩn thận ký hiệu: ở đây $I_0$ là cường độ **cực đại**; một số sách (và trang module của ta) viết $I=4I_0\cos^2\frac\Phi2$ với $I_0$ là cường độ của một nguồn.""", 3,
  why=(r"""Intensity questions ("what is $I$ at phase difference ...", "where is $I=I_0/2$") all come from this one formula; the factor 4 and the energy argument are classic conceptual questions.""",
       r"""Các câu hỏi về cường độ ("$I$ bằng bao nhiêu khi độ lệch pha là ...", "ở đâu $I=I_0/2$") đều xuất phát từ công thức này; thừa số 4 và lập luận năng lượng là các câu hỏi khái niệm kinh điển."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 17) In a two-slit pattern the intensity at the centre of the central maximum is $I_0$. What is the intensity where the phase difference between the two waves is $45^\circ$?""",
        r"""(xem Young và Freedman ch. 35, bài 17) Trong hệ vân hai khe, cường độ tại tâm vân sáng trung tâm là $I_0$. Cường độ tại nơi độ lệch pha giữa hai sóng là $45^\circ$ bằng bao nhiêu?""",
        r"""$I=0.854\,I_0$""",
        r"""$I=I_0\cos^2\frac\Phi2=I_0\cos^2(22.5^\circ)=0.854\,I_0$. Halve the phase difference before taking the cosine.""",
        r"""$I=I_0\cos^2\frac\Phi2=I_0\cos^2(22.5^\circ)=0.854\,I_0$. Nhớ chia đôi độ lệch pha trước khi lấy cos.""",
        chk="rel(cos(45*pi/360)**2, 0.854, 1e-3)"),
      E(r"""At a point $P$ each of two coherent sources alone would give an intensity $I_S=2.0\ \text{W/m}^2$. (a) What is the electric-field amplitude $E$ of one wave? (b) What are the maximum intensity $I_0$ and the average intensity of the interference pattern? Use $\epsilon_0=8.854\times10^{-12}$ F/m and $c=3.00\times10^8$ m/s.""",
        r"""Tại điểm $P$, mỗi nguồn kết hợp khi hoạt động một mình cho cường độ $I_S=2.0\ \text{W/m}^2$. (a) Biên độ điện trường $E$ của một sóng là bao nhiêu? (b) Cường độ cực đại $I_0$ và cường độ trung bình của hệ vân giao thoa là bao nhiêu? Dùng $\epsilon_0=8.854\times10^{-12}$ F/m và $c=3.00\times10^8$ m/s.""",
        r"""(a) $E=38.8$ V/m; (b) $I_0=8.0\ \text{W/m}^2$, $\langle I\rangle=4.0\ \text{W/m}^2$""",
        r"""(a) $I_S=\frac12\epsilon_0cE^2$, so $E=\sqrt{\frac{2I_S}{\epsilon_0c}}=\sqrt{\frac{2(2.0)}{(8.854\times10^{-12})(3.00\times10^8)}}=38.8$ V/m.
(b) $I_0=4I_S=8.0\ \text{W/m}^2$ (amplitude $2E$, intensity times 4); average $\frac{I_0}2=4.0\ \text{W/m}^2=2I_S$: the total energy is conserved.""",
        r"""(a) $I_S=\frac12\epsilon_0cE^2$, nên $E=\sqrt{\frac{2I_S}{\epsilon_0c}}=\sqrt{\frac{2(2.0)}{(8.854\times10^{-12})(3.00\times10^8)}}=38.8$ V/m.
(b) $I_0=4I_S=8.0\ \text{W/m}^2$ (biên độ $2E$, cường độ gấp 4); trung bình $\frac{I_0}2=4.0\ \text{W/m}^2=2I_S$: tổng năng lượng được bảo toàn.""",
        chk=["rel(sqrt(2*2.0/(8.854e-12*3.00e8)), 38.8, 1e-2)", "rel(4*2.0, 8.0)", "rel(4*2.0/2, 4.0)"])]),

S(17, ("Phase difference and path difference", "Độ lệch pha và hiệu đường đi"),
  r"""Link between the two languages: a path difference of one wavelength is a phase difference of $2\pi$, so
$$\phi=\frac{2\pi}\lambda(r_2-r_1)=k(r_2-r_1)=\frac{2\pi d}\lambda\sin\theta,$$
and the intensity becomes $I=I_0\cos^2\left(\frac{\pi d}\lambda\sin\theta\right)$. Maxima ($\cos^2=1$) at $d\sin\theta=m\lambda$, minima at $d\sin\theta=(m+\frac12)\lambda$: the same conditions as before, now with the full shape in between. Near the centre $\sin\theta\approx y/R$, so $I=I_0\cos^2\frac{\pi dy}{\lambda R}$. The blue box matters for thin films: in a medium of index $n$ the wavelength is $\lambda=\lambda_0/n$ and $k=nk_0$, while the frequency does not change. So the same geometric path in glass contains $n$ times more wavelengths.""",
  r"""Cầu nối giữa hai cách nói: hiệu đường đi bằng một bước sóng ứng với độ lệch pha $2\pi$, nên
$$\phi=\frac{2\pi}\lambda(r_2-r_1)=k(r_2-r_1)=\frac{2\pi d}\lambda\sin\theta,$$
và cường độ trở thành $I=I_0\cos^2\left(\frac{\pi d}\lambda\sin\theta\right)$. Cực đại ($\cos^2=1$) khi $d\sin\theta=m\lambda$, cực tiểu khi $d\sin\theta=(m+\frac12)\lambda$: cùng điều kiện như trước, nay có thêm toàn bộ dạng phân bố ở giữa. Gần tâm $\sin\theta\approx y/R$, nên $I=I_0\cos^2\frac{\pi dy}{\lambda R}$. Ô màu xanh rất quan trọng cho màng mỏng: trong môi trường chiết suất $n$, bước sóng là $\lambda=\lambda_0/n$ và $k=nk_0$, còn tần số không đổi. Vì vậy cùng một quãng đường hình học trong thủy tinh chứa số bước sóng nhiều gấp $n$ lần.""", 3,
  why=(r"""Converts any geometry into a phase, and hence into an intensity; the $\lambda_0/n$ rule is the key to all thin-film problems.""",
       r"""Chuyển mọi hình học thành độ lệch pha, rồi thành cường độ; quy tắc $\lambda_0/n$ là chìa khóa của mọi bài màng mỏng."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 19) Light of $600$ nm passes through two narrow slits $0.200$ mm apart. Far away, at $15.0^\circ$ from the centre line, what is the phase difference between the two waves, and what is $I/I_0$ there?""",
        r"""(xem Young và Freedman ch. 35, bài 19) Ánh sáng $600$ nm đi qua hai khe hẹp cách nhau $0.200$ mm. Ở rất xa, tại góc $15.0^\circ$ so với đường trung tâm, độ lệch pha giữa hai sóng là bao nhiêu, và $I/I_0$ tại đó bằng bao nhiêu?""",
        (r"""$\phi=542.1$ rad ($86.27$ cycles); $I/I_0=0.428$""", r"""$\phi=542.1$ rad ($86.27$ chu kỳ); $I/I_0=0.428$"""),
        r"""$\phi=\frac{2\pi d\sin\theta}\lambda=\frac{2\pi(0.200\times10^{-3})\sin15.0^\circ}{600\times10^{-9}}=2\pi(86.273)=542.07$ rad.
$\frac I{I_0}=\cos^2\frac\phi2=\cos^2(86.273\pi)=\cos^2(0.273\pi)=0.428$ (only the fractional part of the number of cycles matters, so keep enough digits: rounding $\phi$ to $542$ rad would change the answer).""",
        r"""$\phi=\frac{2\pi d\sin\theta}\lambda=\frac{2\pi(0.200\times10^{-3})\sin15.0^\circ}{600\times10^{-9}}=2\pi(86.273)=542.07$ rad.
$\frac I{I_0}=\cos^2\frac\phi2=\cos^2(86.273\pi)=\cos^2(0.273\pi)=0.428$ (chỉ phần lẻ của số chu kỳ là quan trọng, nên giữ đủ chữ số: làm tròn $\phi$ thành $542$ rad sẽ làm sai kết quả).""",
        chk=["rel(2*pi*0.200e-3*sin(15*pi/180)/600e-9, 542.1, 1e-3)", "rel(cos(pi*0.200e-3*sin(15*pi/180)/600e-9)**2, 0.428, 1e-2)"]),
      E(r"""The apparatus of Example 3.1 ($d=0.200$ mm, $R=1.00$ m, $\lambda_0=633$ nm) is immersed in water ($n=1.33$). What is the fringe spacing in air and in water?""",
        r"""Bộ thí nghiệm của Ví dụ 3.1 ($d=0.200$ mm, $R=1.00$ m, $\lambda_0=633$ nm) được nhúng vào nước ($n=1.33$). Khoảng vân trong không khí và trong nước là bao nhiêu?""",
        (r"""$3.17$ mm in air; $2.38$ mm in water""", r"""$3.17$ mm trong không khí; $2.38$ mm trong nước"""),
        r"""In air $\Delta y=\frac{R\lambda_0}d=\frac{(1.00)(633\times10^{-9})}{0.200\times10^{-3}}=3.17$ mm. In water $\lambda=\frac{\lambda_0}n=476$ nm, so $\Delta y=\frac{3.17}{1.33}=2.38$ mm: the fringes move closer by the factor $n$.""",
        r"""Trong không khí $\Delta y=\frac{R\lambda_0}d=\frac{(1.00)(633\times10^{-9})}{0.200\times10^{-3}}=3.17$ mm. Trong nước $\lambda=\frac{\lambda_0}n=476$ nm, nên $\Delta y=\frac{3.17}{1.33}=2.38$ mm: các vân sít lại theo hệ số $n$.""",
        chk=["rel(1.00*633e-9/0.200e-3, 3.17e-3, 1e-2)", "rel(633e-9/1.33, 476e-9, 1e-2)", "rel(1.00*633e-9/(1.33*0.200e-3), 2.38e-3, 1e-2)"])]),

S(18, ("Intensity distribution of the two-slit pattern", "Phân bố cường độ của hệ vân hai khe"),
  r"""The graph of $I=I_0\cos^2\frac\phi2$ with three equivalent horizontal axes: position $y$ (maxima every $\lambda R/d$), phase difference $\phi$ (maxima every $2\pi$) and path difference $d\sin\theta$ (maxima every $\lambda$). Read one column: $y=\lambda R/d$, $\phi=2\pi$ and $d\sin\theta=\lambda$ describe the same first-order maximum. All maxima have the same height $I_0$ because the slits are taken infinitely narrow; real slits have a width, and diffraction (next chapter) makes the outer fringes fainter. The question on the slide: yes, this $\cos^2$ curve is the brightness profile of the photographed bands of slide 12.""",
  r"""Đồ thị $I=I_0\cos^2\frac\phi2$ với ba trục hoành tương đương: vị trí $y$ (cực đại cách nhau $\lambda R/d$), độ lệch pha $\phi$ (cực đại cách nhau $2\pi$) và hiệu đường đi $d\sin\theta$ (cực đại cách nhau $\lambda$). Đọc theo một cột: $y=\lambda R/d$, $\phi=2\pi$ và $d\sin\theta=\lambda$ cùng mô tả cực đại bậc một. Mọi cực đại cao bằng nhau $I_0$ vì các khe được coi là hẹp vô hạn; khe thực có bề rộng, và nhiễu xạ (chương sau) làm các vân ở xa mờ dần. Câu hỏi trên slide: đúng vậy, đường $\cos^2$ này chính là phân bố độ sáng của các dải vân trong ảnh chụp ở slide 12.""", 2),

S(19, ("Example 3.3: a directional transmitting antenna array", "Ví dụ 3.3: hệ ăng-ten phát định hướng"),
  r"""Data: $d=10.0$ m, $f=60.0$ MHz, so $\lambda=\frac cf=5.00$ m and $\frac{\pi d}\lambda=2\pi$: $I=I_0\cos^2(2\pi\sin\theta)$ with $I_0=0.020\ \text{W/m}^2$. The distance $700$ m is $\gg d$, so the far-field formula applies.

- (a) $\theta=4.0^\circ$: $2\pi\sin4.0^\circ=0.438$ rad, $\cos^2(0.438)=0.820$, $I=0.016\ \text{W/m}^2$. Calculator in **radians** for the cosine!
- (b) $I=I_0/2$: $\cos(2\pi\sin\theta)=\pm\frac1{\sqrt2}$; nearest to $\theta=0$: $2\pi\sin\theta=\frac\pi4$, $\sin\theta=\frac18$, $\theta=\pm7.2^\circ$.
- (c) $I=0$: $2\pi\sin\theta=\frac\pi2$ or $\frac{3\pi}2$, $\sin\theta=\frac14$ or $\frac34$, $\theta=\pm14.5^\circ,\pm48.6^\circ$.

The figure is that of Example 3.2, and it still fits: $d/\lambda=2$ in both examples, so the maxima are again at $0,\pm30^\circ,\pm90^\circ$ and the zeros are the same as for the $400$ m array.""",
  r"""Dữ kiện: $d=10.0$ m, $f=60.0$ MHz, nên $\lambda=\frac cf=5.00$ m và $\frac{\pi d}\lambda=2\pi$: $I=I_0\cos^2(2\pi\sin\theta)$ với $I_0=0.020\ \text{W/m}^2$. Khoảng cách $700$ m $\gg d$, nên dùng được công thức vùng xa.

- (a) $\theta=4.0^\circ$: $2\pi\sin4.0^\circ=0.438$ rad, $\cos^2(0.438)=0.820$, $I=0.016\ \text{W/m}^2$. Máy tính để chế độ **radian** khi lấy cos!
- (b) $I=I_0/2$: $\cos(2\pi\sin\theta)=\pm\frac1{\sqrt2}$; gần $\theta=0$ nhất: $2\pi\sin\theta=\frac\pi4$, $\sin\theta=\frac18$, $\theta=\pm7.2^\circ$.
- (c) $I=0$: $2\pi\sin\theta=\frac\pi2$ hoặc $\frac{3\pi}2$, $\sin\theta=\frac14$ hoặc $\frac34$, $\theta=\pm14.5^\circ,\pm48.6^\circ$.

Hình vẽ là hình của Ví dụ 3.2 và vẫn đúng: $d/\lambda=2$ trong cả hai ví dụ, nên các cực đại vẫn ở $0,\pm30^\circ,\pm90^\circ$ và các cực tiểu trùng với của hệ ăng-ten $400$ m.""", 3,
  why=(r"""Exam-typical sequence: compute $\lambda$, write $I(\theta)$, then solve for a given intensity. Most lost marks come from a calculator in degrees inside the cosine.""",
       r"""Trình tự điển hình trong đề thi: tính $\lambda$, viết $I(\theta)$, rồi giải với một cường độ cho trước. Phần lớn điểm bị mất do để máy tính ở chế độ độ khi lấy cos."""),
  ex=[E(r"""Two antennas $15.0$ m apart radiate in phase at $60.0$ MHz. Far away, in the direction $\theta=0$ the intensity is $I_0=0.020\ \text{W/m}^2$. At the same distance find (a) the intensity at $\theta=5.0^\circ$; (b) the direction nearest $\theta=0$ where $I=I_0/2$; (c) the direction nearest $\theta=0$ where $I=0$.""",
        r"""Hai ăng-ten cách nhau $15.0$ m phát cùng pha ở $60.0$ MHz. Ở xa, theo hướng $\theta=0$ cường độ là $I_0=0.020\ \text{W/m}^2$. Ở cùng khoảng cách, tìm (a) cường độ tại $\theta=5.0^\circ$; (b) hướng gần $\theta=0$ nhất có $I=I_0/2$; (c) hướng gần $\theta=0$ nhất có $I=0$.""",
        r"""(a) $9.28\times10^{-3}\ \text{W/m}^2$; (b) $\pm4.78^\circ$; (c) $\pm9.59^\circ$""",
        r"""$\lambda=\frac{3.00\times10^8}{60.0\times10^6}=5.00$ m, $\frac{\pi d}\lambda=3\pi$, so $I=I_0\cos^2(3\pi\sin\theta)$.
(a) $3\pi\sin5.0^\circ=0.821$ rad, $\cos^2(0.821)=0.464$, $I=9.28\times10^{-3}\ \text{W/m}^2$.
(b) $3\pi\sin\theta=\frac\pi4$, $\sin\theta=\frac1{12}$, $\theta=\pm4.78^\circ$.
(c) $3\pi\sin\theta=\frac\pi2$, $\sin\theta=\frac16$, $\theta=\pm9.59^\circ$. A wider separation gives a narrower central beam.""",
        r"""$\lambda=\frac{3.00\times10^8}{60.0\times10^6}=5.00$ m, $\frac{\pi d}\lambda=3\pi$, nên $I=I_0\cos^2(3\pi\sin\theta)$.
(a) $3\pi\sin5.0^\circ=0.821$ rad, $\cos^2(0.821)=0.464$, $I=9.28\times10^{-3}\ \text{W/m}^2$.
(b) $3\pi\sin\theta=\frac\pi4$, $\sin\theta=\frac1{12}$, $\theta=\pm4.78^\circ$.
(c) $3\pi\sin\theta=\frac\pi2$, $\sin\theta=\frac16$, $\theta=\pm9.59^\circ$. Hai ăng-ten càng xa nhau thì búp sóng trung tâm càng hẹp.""",
        chk=["rel(0.020*cos(pi*15.0*sin(5*pi/180)/(3.00e8/60.0e6))**2, 9.28e-3, 1e-2)", "rel(asin(Rational(1, 12))*180/pi, 4.78, 1e-2)", "rel(asin(Rational(1, 6))*180/pi, 9.59, 1e-2)"])]),

S(20, ("Thin films: two situations", "Màng mỏng: hai tình huống"),
  r"""Interference also happens without slits. Case 1: light reflected from the **top** and **bottom** surfaces of a thin film (soap bubble, oil on water). The two reflected rays come from the same incident wave, so they are coherent, and at near-normal incidence the lower ray travels an extra $2t$ inside the film. With white light some colours are reinforced and others cancelled: the coloured bands we see. Case 2: an **air wedge** between two glass plates touching at one end. The thickness grows linearly, $t=x\frac hl$, so the fringes are equally spaced straight lines parallel to the line of contact. Two things decide bright or dark: the extra path $2t$ and the **phase shifts at reflection** (next slide).""",
  r"""Giao thoa cũng xảy ra mà không cần khe. Trường hợp 1: ánh sáng phản xạ ở mặt **trên** và mặt **dưới** của một màng mỏng (bong bóng xà phòng, váng dầu trên mặt nước). Hai tia phản xạ đến từ cùng một sóng tới nên chúng kết hợp, và khi tới gần vuông góc, tia dưới đi thêm $2t$ trong màng. Với ánh sáng trắng, một số màu được tăng cường, số khác bị triệt tiêu: đó là các dải màu ta thấy. Trường hợp 2: một **nêm không khí** giữa hai tấm thủy tinh chạm nhau ở một đầu. Bề dày tăng tuyến tính, $t=x\frac hl$, nên các vân là những đường thẳng cách đều, song song với đường tiếp xúc. Hai yếu tố quyết định sáng hay tối: quãng đường thêm $2t$ và **sự dịch pha khi phản xạ** (slide sau).""", 2),

S(21, ("Phase shift on reflection and the thin-film conditions", "Dịch pha khi phản xạ và điều kiện màng mỏng"),
  r"""Rule for the phase shift on reflection (the rope pictures in the bottom row show the mechanical analogue): light travelling in material $a$ and reflected by material $b$ with a **higher** index ($n_a<n_b$, the wave is slower in $b$) gets a **half-cycle** ($\pi$) phase shift, like a pulse on a light rope reflected by a heavy rope; if $n_a>n_b$ there is **no** shift; if $n_a=n_b$ there is no reflection at all.

Thin-film recipe at normal incidence: (1) count the half-cycle shifts of the two reflected waves; (2) use the wavelength **in the film**, $\lambda=\lambda_0/n$.
- No relative shift (zero or two shifts): constructive $2t=m\lambda$, destructive $2t=(m+\frac12)\lambda$.
- One relative half-cycle shift: the conditions swap, constructive $2t=(m+\frac12)\lambda$, destructive $2t=m\lambda$.

Note: the slide gives only the first pair, without saying that it holds when there is no relative phase shift; $\lambda$ there is the wavelength in the film (in terms of the vacuum wavelength, $2nt=m\lambda_0$), and "T" in the legend is the thickness $t$.""",
  r"""Quy tắc dịch pha khi phản xạ (các hình sợi dây ở hàng dưới là tương tự cơ học): ánh sáng truyền trong môi trường $a$ phản xạ trên môi trường $b$ có chiết suất **lớn hơn** ($n_a<n_b$, sóng chậm hơn trong $b$) thì bị dịch pha **nửa chu kỳ** ($\pi$), giống xung trên dây nhẹ phản xạ ở chỗ nối với dây nặng; nếu $n_a>n_b$ thì **không** dịch pha; nếu $n_a=n_b$ thì hoàn toàn không có phản xạ.

Công thức màng mỏng khi tới vuông góc: (1) đếm số lần dịch pha nửa chu kỳ của hai sóng phản xạ; (2) dùng bước sóng **trong màng**, $\lambda=\lambda_0/n$.
- Không có dịch pha tương đối (không hoặc hai lần dịch pha): tăng cường $2t=m\lambda$, triệt tiêu $2t=(m+\frac12)\lambda$.
- Một lần dịch pha nửa chu kỳ tương đối: hai điều kiện đổi chỗ, tăng cường $2t=(m+\frac12)\lambda$, triệt tiêu $2t=m\lambda$.

Lưu ý: slide chỉ cho cặp công thức thứ nhất mà không nói rằng nó chỉ đúng khi không có dịch pha tương đối; $\lambda$ ở đó là bước sóng trong màng (theo bước sóng chân không, $2nt=m\lambda_0$), và "T" trong chú thích là bề dày $t$.""", 3,
  why=(r"""Thin-film questions (soap-bubble colours, coatings, wedges) are graded on two steps: the count of phase shifts and the use of $\lambda_0/n$. Skipping either one swaps bright and dark or gives a wrong thickness.""",
       r"""Các câu hỏi màng mỏng (màu bong bóng xà phòng, lớp phủ, nêm) được chấm theo hai bước: đếm số lần dịch pha và dùng $\lambda_0/n$. Bỏ qua một trong hai bước sẽ đảo sáng thành tối hoặc cho sai bề dày."""),
  ex=[E(r"""A soap film ($n=1.33$) in air is $300$ nm thick and is viewed in reflected white light at normal incidence. Which visible wavelength (380–750 nm) is most strongly reflected, and which is missing from the reflection?""",
        r"""Một màng xà phòng ($n=1.33$) trong không khí dày $300$ nm, được quan sát bằng ánh sáng trắng phản xạ, tới vuông góc. Bước sóng khả kiến nào (380–750 nm) được phản xạ mạnh nhất, và bước sóng nào vắng mặt trong ánh sáng phản xạ?""",
        (r"""Strongest: $532$ nm (green); missing: $399$ nm (violet)""", r"""Mạnh nhất: $532$ nm (lục); vắng mặt: $399$ nm (tím)"""),
        r"""Top reflection air to soap ($1.00<1.33$): half-cycle shift. Bottom reflection soap to air: no shift. One relative shift, so the conditions are swapped. $2nt=2(1.33)(300)=798$ nm.
Constructive: $2nt=(m+\frac12)\lambda_0$, $\lambda_0=\frac{798}{m+1/2}=1596,\ 532,\ 319$ nm: only $532$ nm is visible.
Destructive: $2nt=m\lambda_0$, $\lambda_0=798,\ 399,\ 266$ nm: only $399$ nm is visible. The reflected light looks greenish.""",
        r"""Phản xạ ở mặt trên, không khí sang xà phòng ($1.00<1.33$): dịch pha nửa chu kỳ. Phản xạ ở mặt dưới, xà phòng sang không khí: không dịch pha. Một lần dịch pha tương đối, nên hai điều kiện đổi chỗ. $2nt=2(1.33)(300)=798$ nm.
Tăng cường: $2nt=(m+\frac12)\lambda_0$, $\lambda_0=\frac{798}{m+1/2}=1596,\ 532,\ 319$ nm: chỉ $532$ nm là khả kiến.
Triệt tiêu: $2nt=m\lambda_0$, $\lambda_0=798,\ 399,\ 266$ nm: chỉ $399$ nm là khả kiến. Ánh sáng phản xạ có màu xanh lục.""",
        chk=["rel(2*1.33*300/Rational(3, 2), 532)", "rel(2*1.33*300/2, 399)", "2*1.33*300/Rational(1, 2) > 750 and 2*1.33*300/Rational(5, 2) < 380", "2*1.33*300 > 750 and 2*1.33*300/3 < 380"])]),

S(22, ("Thin and thick films", "Màng mỏng và màng dày"),
  r"""Why must the film be **thin**? Ordinary light is emitted in bursts (wave trains) only a few micrometres long. In a thin film the two reflected waves are parts of the **same** burst, so they are coherent and interfere. In a thick film (a window pane, a few millimetres) the wave reflected at the back surface belongs to a different burst from the one reflected at the front; their phase difference is random and the interference averages out. So thin-film colours need thicknesses from a fraction of a wavelength up to a few micrometres. Laser light has far longer wave trains, which is why a laser shows fringes even with thick plates.""",
  r"""Vì sao màng phải **mỏng**? Ánh sáng thông thường được phát ra thành các đoàn sóng chỉ dài vài micromét. Trong màng mỏng, hai sóng phản xạ là hai phần của **cùng** một đoàn sóng, nên chúng kết hợp và giao thoa. Trong màng dày (tấm kính cửa sổ dày vài milimét), sóng phản xạ ở mặt sau thuộc một đoàn sóng khác với sóng phản xạ ở mặt trước; độ lệch pha giữa chúng ngẫu nhiên và giao thoa bị trung bình hóa. Vì vậy màu sắc màng mỏng chỉ xuất hiện với bề dày từ một phần bước sóng tới vài micromét. Ánh sáng laser có đoàn sóng dài hơn rất nhiều, nên laser cho vân ngay cả với tấm dày.""", 2,
  ex=[E(r"""A window pane is $4.0$ mm thick ($n=1.50$). Compare the extra optical path $2nt$ of the wave reflected at the back surface with a wave train $3\ \mu\text{m}$ long. Can we see thin-film colours in sunlight?""",
        r"""Một tấm kính cửa sổ dày $4.0$ mm ($n=1.50$). So sánh quang trình thêm $2nt$ của sóng phản xạ ở mặt sau với một đoàn sóng dài $3\ \mu\text{m}$. Có thấy màu giao thoa màng mỏng dưới ánh nắng không?""",
        (r"""$2nt=12$ mm, about $4000$ times the wave-train length: no colours""", r"""$2nt=12$ mm, khoảng $4000$ lần chiều dài đoàn sóng: không có màu"""),
        r"""$2nt=2(1.50)(4.0\times10^{-3})=1.2\times10^{-2}$ m $=12$ mm, and $\frac{1.2\times10^{-2}}{3\times10^{-6}}=4000$. The two reflected waves never belong to the same burst, so they are incoherent: the intensities just add and no colours appear.""",
        r"""$2nt=2(1.50)(4.0\times10^{-3})=1.2\times10^{-2}$ m $=12$ mm, và $\frac{1.2\times10^{-2}}{3\times10^{-6}}=4000$. Hai sóng phản xạ không bao giờ thuộc cùng một đoàn sóng nên không kết hợp: cường độ chỉ cộng lại và không xuất hiện màu.""",
        chk=["rel(2*1.50*4.0e-3, 1.2e-2)", "rel(2*1.50*4.0e-3/3e-6, 4000)"])]),

S(23, ("Example 3.4: air wedge between two glass plates", "Ví dụ 3.4: nêm không khí giữa hai tấm thủy tinh"),
  r"""Air wedge: microscope slides $l=10.0$ cm long, a paper $h=0.0200$ mm thick at the far end, $\lambda_0=500$ nm. Phase shifts: reflection at the bottom of the top plate (glass to air) has no shift; reflection at the top of the lower plate (air to glass) has a half-cycle shift. One relative shift, so **dark** fringes satisfy $2t=m\lambda_0$ (in air $\lambda=\lambda_0$). Similar triangles: $\frac tx=\frac hl$, so the dark fringes are at
$$x=m\frac{l\lambda_0}{2h}=m\frac{(0.100)(500\times10^{-9})}{2(0.0200\times10^{-3})}=m\,(1.25\ \text{mm}).$$
The spacing is $1.25$ mm. At the line of contact ($m=0$, $t=0$) the fringe is **dark**: with zero path difference only the half-cycle shift can cancel the waves, so this dark line is the experimental proof of the phase shift. Bonus: $2h/\lambda_0=80$, so there are $81$ dark fringes along the plates.""",
  r"""Nêm không khí: hai lam kính hiển vi dài $l=10.0$ cm, một mảnh giấy dày $h=0.0200$ mm kê ở đầu kia, $\lambda_0=500$ nm. Dịch pha: phản xạ ở mặt dưới tấm trên (thủy tinh sang không khí) không dịch pha; phản xạ ở mặt trên tấm dưới (không khí sang thủy tinh) dịch pha nửa chu kỳ. Một lần dịch pha tương đối, nên vân **tối** thỏa mãn $2t=m\lambda_0$ (trong không khí $\lambda=\lambda_0$). Tam giác đồng dạng: $\frac tx=\frac hl$, nên các vân tối nằm tại
$$x=m\frac{l\lambda_0}{2h}=m\frac{(0.100)(500\times10^{-9})}{2(0.0200\times10^{-3})}=m\,(1.25\ \text{mm}).$$
Khoảng vân là $1.25$ mm. Tại đường tiếp xúc ($m=0$, $t=0$) vân **tối**: khi hiệu đường đi bằng không thì chỉ có dịch pha nửa chu kỳ mới triệt tiêu được hai sóng, nên vạch tối này là bằng chứng thực nghiệm của sự dịch pha. Thêm: $2h/\lambda_0=80$, nên dọc hai tấm có $81$ vân tối.""", 3,
  why=(r"""The air wedge is a classic exam problem: the spacing $\frac{l\lambda}{2h}$, or the thickness $h$ from a measured spacing, and the colour of the contact line.""",
       r"""Nêm không khí là bài thi kinh điển: khoảng vân $\frac{l\lambda}{2h}$, hoặc bề dày $h$ từ khoảng vân đo được, và màu của đường tiếp xúc."""),
  ex=[E(r"""Two flat glass plates $12.0$ cm long touch at one end and are separated by a thin wire at the other. In reflected light of $589$ nm the dark fringes are $0.600$ mm apart. What is the diameter of the wire?""",
        r"""Hai tấm thủy tinh phẳng dài $12.0$ cm chạm nhau ở một đầu và được kê bằng một sợi dây mảnh ở đầu kia. Trong ánh sáng phản xạ $589$ nm, các vân tối cách nhau $0.600$ mm. Đường kính sợi dây là bao nhiêu?""",
        r"""$h=5.89\times10^{-5}$ m $=58.9\ \mu\text{m}$""",
        r"""Air wedge: neighbouring dark fringes differ in thickness by $\lambda_0/2$, so $\Delta x=\frac{l\lambda_0}{2h}$ and $h=\frac{l\lambda_0}{2\Delta x}=\frac{(0.120)(589\times10^{-9})}{2(0.600\times10^{-3})}=5.89\times10^{-5}$ m.""",
        r"""Nêm không khí: hai vân tối liên tiếp có bề dày chênh nhau $\lambda_0/2$, nên $\Delta x=\frac{l\lambda_0}{2h}$ và $h=\frac{l\lambda_0}{2\Delta x}=\frac{(0.120)(589\times10^{-9})}{2(0.600\times10^{-3})}=5.89\times10^{-5}$ m.""",
        chk="rel(0.120*589e-9/(2*0.600e-3), 5.89e-5)")]),

S(24, ("Example 3.5: a water wedge", "Ví dụ 3.5: nêm nước"),
  r"""Same wedge, now filled with water ($n=1.33$) between glass plates ($n=1.52$). Top reflection, glass to water: into a lower index, no shift. Bottom reflection, water to glass: into a higher index, half-cycle shift. Still one relative shift, so dark fringes at $2t=m\lambda$, but now $\lambda=\lambda_0/n$ is the wavelength **in water**:
$$x=m\frac{l\lambda_0}{2nh}=m\frac{(0.100)(500\times10^{-9})}{1.33\times2\times(0.0200\times10^{-3})}=m\,(0.94\ \text{mm}).$$
The fringes move closer by the factor $n$ ($1.25/1.33=0.94$ mm), and the line of contact is still dark.""",
  r"""Cùng cái nêm đó, nay chứa nước ($n=1.33$) giữa hai tấm thủy tinh ($n=1.52$). Phản xạ mặt trên, thủy tinh sang nước: sang chiết suất nhỏ hơn, không dịch pha. Phản xạ mặt dưới, nước sang thủy tinh: sang chiết suất lớn hơn, dịch pha nửa chu kỳ. Vẫn một lần dịch pha tương đối, nên vân tối tại $2t=m\lambda$, nhưng nay $\lambda=\lambda_0/n$ là bước sóng **trong nước**:
$$x=m\frac{l\lambda_0}{2nh}=m\frac{(0.100)(500\times10^{-9})}{1.33\times2\times(0.0200\times10^{-3})}=m\,(0.94\ \text{mm}).$$
Các vân sít lại theo hệ số $n$ ($1.25/1.33=0.94$ mm), và đường tiếp xúc vẫn tối.""", 3,
  why=(r"""Shows the $\lambda_0/n$ rule at work; the contact line stays dark because the count of phase shifts did not change.""",
       r"""Cho thấy quy tắc $\lambda_0/n$ trong thực tế; đường tiếp xúc vẫn tối vì số lần dịch pha không đổi."""),
  ex=[E(r"""The wedge of Example 3.4 ($l=10.0$ cm, $h=0.0200$ mm, $\lambda_0=500$ nm, glass $n=1.52$) is filled with oil of index $1.45$. What is the fringe spacing, and is the line of contact bright or dark?""",
        r"""Nêm của Ví dụ 3.4 ($l=10.0$ cm, $h=0.0200$ mm, $\lambda_0=500$ nm, thủy tinh $n=1.52$) được đổ đầy dầu chiết suất $1.45$. Khoảng vân là bao nhiêu, và đường tiếp xúc sáng hay tối?""",
        (r"""$0.862$ mm; dark""", r"""$0.862$ mm; tối"""),
        r"""Glass to oil ($1.52>1.45$): no shift; oil to glass ($1.45<1.52$): half-cycle shift. One relative shift, so dark fringes at $2t=m\frac{\lambda_0}n$ and the contact line ($t=0$) is dark. Spacing $\Delta x=\frac{l\lambda_0}{2nh}=\frac{(0.100)(500\times10^{-9})}{2(1.45)(0.0200\times10^{-3})}=8.62\times10^{-4}$ m.""",
        r"""Thủy tinh sang dầu ($1.52>1.45$): không dịch pha; dầu sang thủy tinh ($1.45<1.52$): dịch pha nửa chu kỳ. Một lần dịch pha tương đối, nên vân tối tại $2t=m\frac{\lambda_0}n$ và đường tiếp xúc ($t=0$) tối. Khoảng vân $\Delta x=\frac{l\lambda_0}{2nh}=\frac{(0.100)(500\times10^{-9})}{2(1.45)(0.0200\times10^{-3})}=8.62\times10^{-4}$ m.""",
        chk="rel(0.100*500e-9/(2*1.45*0.0200e-3), 0.862e-3, 1e-2)")]),

S(25, ("Example 3.6: plastic, grease and flint glass", "Ví dụ 3.6: nhựa, mỡ silicon và thủy tinh flint"),
  r"""Now the indices increase downwards: plastic $1.40$, silicone grease $1.50$, flint glass $1.60$. Both reflections (plastic to grease, grease to glass) go into a higher index, so **both** get a half-cycle shift and there is **no relative** shift. Now $2t=m\lambda$ is the condition for **bright** fringes, with $\lambda=\lambda_0/1.50$:
$$x=m\frac{l\lambda_0}{2nh}=m\frac{(0.100)(500\times10^{-9})}{1.50\times2\times(0.0200\times10^{-3})}=m\,(0.833\ \text{mm}).$$
The spacing is $0.833$ mm and the line of contact is now **bright**. Comparing the three examples: the spacing depends only on the index of the wedge material, the colour of the contact line only on the number of phase shifts.""",
  r"""Bây giờ chiết suất tăng dần từ trên xuống: nhựa $1.40$, mỡ silicon $1.50$, thủy tinh flint $1.60$. Cả hai phản xạ (nhựa sang mỡ, mỡ sang thủy tinh) đều sang chiết suất lớn hơn, nên **cả hai** đều dịch pha nửa chu kỳ và **không có** dịch pha tương đối. Nay $2t=m\lambda$ là điều kiện vân **sáng**, với $\lambda=\lambda_0/1.50$:
$$x=m\frac{l\lambda_0}{2nh}=m\frac{(0.100)(500\times10^{-9})}{1.50\times2\times(0.0200\times10^{-3})}=m\,(0.833\ \text{mm}).$$
Khoảng vân là $0.833$ mm và đường tiếp xúc nay **sáng**. So sánh ba ví dụ: khoảng vân chỉ phụ thuộc chiết suất của chất trong nêm, còn màu của đường tiếp xúc chỉ phụ thuộc số lần dịch pha.""", 3,
  why=(r"""The only case of the three where the contact line is bright: the exam tests whether you count the shifts instead of memorising "the contact line is dark".""",
       r"""Trường hợp duy nhất trong ba ví dụ có đường tiếp xúc sáng: đề thi kiểm tra xem bạn có đếm số lần dịch pha hay chỉ học thuộc "đường tiếp xúc là tối"."""),
  ex=[E(r"""In Example 3.6 the flint-glass bottom plate is replaced by crown glass of index $1.45$ (plastic $1.40$ on top, grease $1.50$ in the wedge, same $l$, $h$, $\lambda_0$). Is the line of contact bright or dark, and what is the fringe spacing?""",
        r"""Trong Ví dụ 3.6, tấm đáy thủy tinh flint được thay bằng thủy tinh crown chiết suất $1.45$ (nhựa $1.40$ ở trên, mỡ $1.50$ trong nêm, cùng $l$, $h$, $\lambda_0$). Đường tiếp xúc sáng hay tối, và khoảng vân là bao nhiêu?""",
        (r"""Dark; $0.833$ mm""", r"""Tối; $0.833$ mm"""),
        r"""Plastic to grease ($1.40<1.50$): half-cycle shift. Grease to crown glass ($1.50>1.45$): no shift. One relative shift, so the contact line ($t=0$) is dark. The wedge material is unchanged, so the spacing is still $\frac{l\lambda_0}{2nh}=\frac{(0.100)(500\times10^{-9})}{2(1.50)(0.0200\times10^{-3})}=0.833$ mm.""",
        r"""Nhựa sang mỡ ($1.40<1.50$): dịch pha nửa chu kỳ. Mỡ sang thủy tinh crown ($1.50>1.45$): không dịch pha. Một lần dịch pha tương đối, nên đường tiếp xúc ($t=0$) tối. Chất trong nêm không đổi nên khoảng vân vẫn là $\frac{l\lambda_0}{2nh}=\frac{(0.100)(500\times10^{-9})}{2(1.50)(0.0200\times10^{-3})}=0.833$ mm.""",
        chk="rel(0.100*500e-9/(2*1.50*0.0200e-3), 0.833e-3, 1e-2)")]),

S(26, ("Newton's rings", "Vân tròn Newton"),
  r"""A convex lens resting on a flat glass plate traps an air film whose thickness $t$ grows from zero at the point of contact. The fringes of equal thickness are now circles: **Newton's rings**. Same physics as the air wedge: one relative half-cycle shift (at the air-to-glass reflection), so the centre ($t=0$) is **dark**, as in the photograph, and the dark rings satisfy $2t=m\lambda$. For a lens surface of radius of curvature $R$, geometry gives $r^2=2Rt-t^2\approx2Rt$, so $t\approx\frac{r^2}{2R}$ and the dark rings have radii $r_m=\sqrt{m\lambda R}$. The rings get closer together as $r$ grows, exactly as in the photo. Opticians use the rings to check the shape of lens surfaces.""",
  r"""Một thấu kính lồi đặt trên tấm thủy tinh phẳng tạo ra một lớp không khí có bề dày $t$ tăng dần từ không tại điểm tiếp xúc. Các vân cùng độ dày nay là những đường tròn: **vân tròn Newton**. Vật lý giống nêm không khí: một lần dịch pha nửa chu kỳ tương đối (ở phản xạ không khí sang thủy tinh), nên tâm ($t=0$) **tối**, như trong ảnh, và các vân tối thỏa mãn $2t=m\lambda$. Với mặt thấu kính có bán kính cong $R$, hình học cho $r^2=2Rt-t^2\approx2Rt$, nên $t\approx\frac{r^2}{2R}$ và các vân tối có bán kính $r_m=\sqrt{m\lambda R}$. Các vân càng ra xa càng sít nhau, đúng như trong ảnh. Thợ quang học dùng vân Newton để kiểm tra hình dạng mặt thấu kính.""", 2,
  ex=[E(r"""A plano-convex lens whose curved surface has radius of curvature $1.00$ m rests on a flat glass plate and is viewed in reflected light of $589$ nm. Counting the central dark spot as $m=0$, find the radius of the dark ring $m=10$ and the thickness of the air film there.""",
        r"""Một thấu kính phẳng-lồi có mặt cong bán kính $1.00$ m đặt trên tấm thủy tinh phẳng, quan sát bằng ánh sáng phản xạ $589$ nm. Coi vết tối ở tâm là $m=0$, tìm bán kính vân tối $m=10$ và bề dày lớp không khí tại đó.""",
        r"""$r_{10}=2.43$ mm; $t=2.95\ \mu\text{m}$""",
        r"""Dark rings: $2t=m\lambda$, so $t=\frac{10(589\times10^{-9})}2=2.95\times10^{-6}$ m. With $t=\frac{r^2}{2R}$: $r=\sqrt{2Rt}=\sqrt{m\lambda R}=\sqrt{10(589\times10^{-9})(1.00)}=2.43\times10^{-3}$ m.""",
        r"""Vân tối: $2t=m\lambda$, nên $t=\frac{10(589\times10^{-9})}2=2.95\times10^{-6}$ m. Với $t=\frac{r^2}{2R}$: $r=\sqrt{2Rt}=\sqrt{m\lambda R}=\sqrt{10(589\times10^{-9})(1.00)}=2.43\times10^{-3}$ m.""",
        chk=["rel(10*589e-9/2, 2.95e-6, 1e-2)", "rel(sqrt(10*589e-9*1.00), 2.43e-3, 1e-2)"])]),

S(27, ("Non-reflective and reflective coatings", "Lớp phủ chống phản xạ và lớp phủ phản xạ"),
  r"""A **non-reflective coating** is a film with $n_{\text{air}}<n_{\text{film}}<n_{\text{glass}}$ on a lens. Both reflections go into a higher index, so both have a half-cycle shift: no relative shift. Destructive interference then needs $2t=\frac12\lambda$ for the thinnest film: $t=\frac\lambda4=\frac{\lambda_0}{4n_{\text{film}}}$, a **quarter-wave** film (the wavelength in the film!). The usual material is $\text{MgF}_2$ ($n=1.38$), designed for the middle of the spectrum ($550$ nm); red and blue are still partly reflected, so coated lenses look purplish. The cancellation is not complete because the two reflected waves have different amplitudes. Reverse use: a quarter-wave film with $n_{\text{film}}>n_{\text{glass}}$ has one relative shift and **reinforces** the reflection: reflective coatings, infrared heat reflectors, mirrored sunglasses. Light that is not reflected is transmitted, which is why anti-reflection layers raise the efficiency of solar cells.""",
  r"""**Lớp phủ chống phản xạ** là một màng có $n_{\text{kk}}<n_{\text{màng}}<n_{\text{thủy tinh}}$ phủ trên thấu kính. Cả hai phản xạ đều sang chiết suất lớn hơn nên đều dịch pha nửa chu kỳ: không có dịch pha tương đối. Khi đó giao thoa triệt tiêu với màng mỏng nhất cần $2t=\frac12\lambda$: $t=\frac\lambda4=\frac{\lambda_0}{4n_{\text{màng}}}$, màng **một phần tư bước sóng** (bước sóng trong màng!). Vật liệu thường dùng là $\text{MgF}_2$ ($n=1.38$), thiết kế cho giữa phổ ($550$ nm); đỏ và lam vẫn bị phản xạ một phần, nên thấu kính phủ có ánh tím. Sự triệt tiêu không hoàn toàn vì hai sóng phản xạ có biên độ khác nhau. Dùng ngược lại: màng một phần tư bước sóng với $n_{\text{màng}}>n_{\text{thủy tinh}}$ có một lần dịch pha tương đối và **tăng cường** phản xạ: lớp phủ phản xạ, tấm phản xạ nhiệt hồng ngoại, kính râm tráng gương. Ánh sáng không bị phản xạ thì truyền qua, vì vậy lớp chống phản xạ làm tăng hiệu suất pin mặt trời.""", 3,
  why=(r"""Quarter-wave coatings are a standard exam question (minimum thickness $\frac{\lambda_0}{4n}$, which wavelengths are cancelled or enhanced), and an everyday application.""",
       r"""Lớp phủ một phần tư bước sóng là câu hỏi thi quen thuộc (bề dày tối thiểu $\frac{\lambda_0}{4n}$, bước sóng nào bị triệt tiêu hay tăng cường), và là ứng dụng hằng ngày."""),
  ex=[E(r"""(cf. Young and Freedman ch. 35, problem 35) A glass lens ($n=1.52$) is coated with $\text{MgF}_2$ ($n=1.38$). (a) What minimum coating thickness cancels reflected light of $600$ nm at normal incidence? (b) Is any other visible wavelength cancelled?""",
        r"""(xem Young và Freedman ch. 35, bài 35) Một thấu kính thủy tinh ($n=1.52$) được phủ $\text{MgF}_2$ ($n=1.38$). (a) Bề dày lớp phủ tối thiểu để triệt tiêu ánh sáng phản xạ $600$ nm khi tới vuông góc là bao nhiêu? (b) Có bước sóng khả kiến nào khác bị triệt tiêu không?""",
        (r"""(a) $t=109$ nm; (b) no (the next one is $200$ nm, ultraviolet)""", r"""(a) $t=109$ nm; (b) không (bước sóng kế tiếp là $200$ nm, tử ngoại)"""),
        r"""(a) Air to $\text{MgF}_2$ and $\text{MgF}_2$ to glass are both into a higher index: two shifts, no relative shift. Destructive: $2nt=(m+\frac12)\lambda_0$; minimum $m=0$: $t=\frac{\lambda_0}{4n}=\frac{600}{4(1.38)}=109$ nm.
(b) With this $t$, $2nt=300$ nm, so cancelled wavelengths are $\lambda_0=\frac{300}{m+1/2}=600,\ 200,\dots$ nm: no other visible one.""",
        r"""(a) Không khí sang $\text{MgF}_2$ và $\text{MgF}_2$ sang thủy tinh đều sang chiết suất lớn hơn: hai lần dịch pha, không có dịch pha tương đối. Triệt tiêu: $2nt=(m+\frac12)\lambda_0$; nhỏ nhất $m=0$: $t=\frac{\lambda_0}{4n}=\frac{600}{4(1.38)}=109$ nm.
(b) Với bề dày này $2nt=300$ nm, nên các bước sóng bị triệt tiêu là $\lambda_0=\frac{300}{m+1/2}=600,\ 200,\dots$ nm: không có bước sóng khả kiến nào khác.""",
        chk=["rel(600/(4*1.38), 109, 1e-2)", "rel(2*1.38*(600/(4*1.38))/Rational(3, 2), 200)"]),
      E(r"""(cf. Young and Freedman ch. 35, problem 26) A plastic film ($n=1.65$) is applied to window glass ($n=1.50$) to increase reflection of $600$ nm light. What are the minimum and the next possible film thicknesses for constructive interference of the reflected light?""",
        r"""(xem Young và Freedman ch. 35, bài 26) Một màng nhựa ($n=1.65$) được dán lên kính cửa ($n=1.50$) để tăng phản xạ ánh sáng $600$ nm. Bề dày màng nhỏ nhất và bề dày kế tiếp cho giao thoa tăng cường của ánh sáng phản xạ là bao nhiêu?""",
        (r"""$90.9$ nm and $273$ nm""", r"""$90.9$ nm và $273$ nm"""),
        r"""Air to film ($1.00<1.65$): half-cycle shift; film to glass ($1.65>1.50$): no shift. One relative shift, so constructive needs $2nt=(m+\frac12)\lambda_0$.
$m=0$: $t=\frac{\lambda_0}{4n}=\frac{600}{4(1.65)}=90.9$ nm; $m=1$: $t=\frac{3\lambda_0}{4n}=273$ nm.""",
        r"""Không khí sang màng ($1.00<1.65$): dịch pha nửa chu kỳ; màng sang kính ($1.65>1.50$): không dịch pha. Một lần dịch pha tương đối, nên tăng cường cần $2nt=(m+\frac12)\lambda_0$.
$m=0$: $t=\frac{\lambda_0}{4n}=\frac{600}{4(1.65)}=90.9$ nm; $m=1$: $t=\frac{3\lambda_0}{4n}=273$ nm.""",
        chk=["rel(600/(4*1.65), 90.9, 1e-2)", "rel(3*600/(4*1.65), 273, 1e-2)"])]),

S(28, ("The Michelson interferometer", "Giao thoa kế Michelson"),
  r"""The **Michelson interferometer** splits one beam in two at the half-silvered plate $C$ (beam splitter), sends the halves to two mirrors ($M_1$ fixed, $M_2$ movable with a micrometer screw) and recombines them at the eye. The compensator plate $D$ makes both rays cross the same thickness of glass, so only the arm lengths $L_1$, $L_2$ matter: the path difference is $2(L_2-L_1)$, because each arm is travelled twice. Moving $M_2$ by $\frac\lambda2$ changes the path difference by $\lambda$ and shifts the pattern by one fringe. Hence, counting $m$ fringes for a displacement $y$:
$$y=m\frac\lambda2,\qquad\lambda=\frac{2y}m.$$
Note: the slide prints $\lambda=\frac{2y}{m2}$; the correct formula is $\lambda=\frac{2y}m$. Counting thousands of fringes gives very precise wavelengths and lengths; the same idea, with 4 km arms, detects gravitational waves (LIGO).""",
  r"""**Giao thoa kế Michelson** tách một chùm thành hai tại bản thủy tinh mạ bạc mỏng $C$ (bản chia chùm), đưa hai nửa tới hai gương ($M_1$ cố định, $M_2$ di chuyển được nhờ vít vi chỉnh) rồi hợp chúng lại ở mắt. Bản bù $D$ làm cho hai tia đi qua cùng một bề dày thủy tinh, nên chỉ chiều dài hai nhánh $L_1$, $L_2$ là quan trọng: hiệu đường đi là $2(L_2-L_1)$, vì mỗi nhánh được đi hai lần. Dịch $M_2$ một đoạn $\frac\lambda2$ làm hiệu đường đi thay đổi $\lambda$ và hệ vân dịch đi một vân. Do đó, đếm được $m$ vân khi gương dịch một đoạn $y$:
$$y=m\frac\lambda2,\qquad\lambda=\frac{2y}m.$$
Lưu ý: slide in $\lambda=\frac{2y}{m2}$; công thức đúng là $\lambda=\frac{2y}m$. Đếm hàng nghìn vân cho phép đo bước sóng và độ dài rất chính xác; cùng ý tưởng này, với hai nhánh dài 4 km, được dùng để phát hiện sóng hấp dẫn (LIGO).""", 3,
  why=(r"""Exam questions: a wavelength or a distance from a fringe count; the factor 2 of the double pass is the usual trap.""",
       r"""Câu hỏi thi: tìm bước sóng hoặc khoảng dịch chuyển từ số vân đếm được; thừa số 2 do ánh sáng đi hai lượt là bẫy thường gặp."""),
  ex=[E(r"""While the movable mirror of a Michelson interferometer is moved by $0.250$ mm, $790$ fringes cross the crosshair. What is the wavelength of the light?""",
        r"""Khi gương di động của giao thoa kế Michelson dịch đi $0.250$ mm, có $790$ vân đi qua vạch chữ thập của thị kính. Bước sóng ánh sáng là bao nhiêu?""",
        r"""$\lambda=633$ nm""",
        r"""Each fringe corresponds to a mirror displacement of $\frac\lambda2$, so $\lambda=\frac{2y}m=\frac{2(0.250\times10^{-3})}{790}=6.33\times10^{-7}$ m. (Forgetting the 2 would give $316$ nm.)""",
        r"""Mỗi vân ứng với gương dịch đi $\frac\lambda2$, nên $\lambda=\frac{2y}m=\frac{2(0.250\times10^{-3})}{790}=6.33\times10^{-7}$ m. (Quên thừa số 2 sẽ được $316$ nm.)""",
        chk=["rel(2*0.250e-3/790, 633e-9, 1e-2)", "rel(0.250e-3/790, 316e-9, 1e-2)"]),
      E(r"""A plastic sheet $5.0\ \mu\text{m}$ thick with $n=1.40$ is placed perpendicular to the beam in one arm of a Michelson interferometer lit with $500$ nm light. By how many fringes does the pattern shift?""",
        r"""Một tấm nhựa dày $5.0\ \mu\text{m}$, $n=1.40$, được đặt vuông góc với chùm sáng trong một nhánh của giao thoa kế Michelson chiếu ánh sáng $500$ nm. Hệ vân dịch đi bao nhiêu vân?""",
        (r"""$8$ fringes""", r"""$8$ vân"""),
        r"""Inside the sheet the light covers the thickness $L$ with $\frac{nL}\lambda$ wavelengths instead of $\frac L\lambda$, and it crosses the sheet twice. Extra path in wavelengths: $N=\frac{2(n-1)L}\lambda=\frac{2(0.40)(5.0\times10^{-6})}{500\times10^{-9}}=8$.""",
        r"""Trong tấm nhựa, ánh sáng đi hết bề dày $L$ với $\frac{nL}\lambda$ bước sóng thay vì $\frac L\lambda$, và đi qua tấm hai lần. Quang trình thêm tính bằng số bước sóng: $N=\frac{2(n-1)L}\lambda=\frac{2(0.40)(5.0\times10^{-6})}{500\times10^{-9}}=8$.""",
        chk="rel(2*(1.40 - 1)*5.0e-6/500e-9, 8)")]),

S(29, ("Summary of §3", "Tóm tắt §3"),
  r"""Summary in five pictures, one per part: coherent sources and the conditions $r_2-r_1=m\lambda$ or $(m+\frac12)\lambda$; the two-slit geometry $r_2-r_1=d\sin\theta$; the phasor result $E_P=2E|\cos\frac\phi2|$ and $I=I_0\cos^2\frac\phi2$; the Michelson interferometer $y=m\frac\lambda2$; thin films (count the phase shifts, use $\lambda_0/n$). Before the exam, be able to write each formula and say which picture it belongs to.""",
  r"""Tóm tắt bằng năm hình, mỗi hình một phần: nguồn kết hợp và điều kiện $r_2-r_1=m\lambda$ hoặc $(m+\frac12)\lambda$; hình học hai khe $r_2-r_1=d\sin\theta$; kết quả vectơ quay $E_P=2E|\cos\frac\phi2|$ và $I=I_0\cos^2\frac\phi2$; giao thoa kế Michelson $y=m\frac\lambda2$; màng mỏng (đếm số lần dịch pha, dùng $\lambda_0/n$). Trước kỳ thi, hãy viết được từng công thức và nói được nó thuộc hình nào.""", 1),

S(30, ("Closing: winter optical phenomena", "Kết thúc: các hiện tượng quang học mùa đông"),
  r"""Closing slide with winter phenomena. Most of them are **not** interference: light pillars are reflections of city lights from flat ice crystals floating in the air; halos come from refraction in hexagonal ice crystals; diamond dust is sunlight glinting on tiny ice crystals; the aurora is light **emitted** by oxygen and nitrogen atoms excited by particles from the Sun (quantum optics). The star-shaped spikes around the Christmas-tree lights in the photo come from diffraction at the camera aperture, the topic of the next lecture.""",
  r"""Slide kết thúc với các hiện tượng mùa đông. Phần lớn chúng **không** phải giao thoa: cột sáng là ánh đèn thành phố phản xạ trên các tinh thể băng dẹt lơ lửng trong không khí; quầng sáng (halo) do khúc xạ trong các tinh thể băng lục giác; "bụi kim cương" là ánh nắng lấp lánh trên những tinh thể băng rất nhỏ; cực quang là ánh sáng **phát xạ** bởi các nguyên tử oxy và nitơ bị kích thích bởi hạt từ Mặt Trời (quang học lượng tử). Các tia hình sao quanh đèn cây thông Noel trong ảnh là do nhiễu xạ ở khẩu độ của máy ảnh, chủ đề của bài sau.""", 1),
]
