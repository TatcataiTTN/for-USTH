# -*- coding: utf-8 -*-
"""Physics II, Lecture L11 (optics deck 4 "Diffraction", slides 1-30 of 30, printed page numbers 101-130): Fresnel and Fraunhofer
diffraction, single slit (dark fringes, intensity), multiple slits, diffraction grating (spectra, spectrographs, resolving power),
X-ray diffraction (Bragg), circular apertures and Rayleigh's criterion, holography."""
from lec_lib import S, E

LECTURE = dict(id="L11", pages=30,
    title=("Diffraction: single slit, multiple slits, gratings, X-rays, resolving power, holography",
           "Nhiễu xạ: khe đơn, nhiều khe, cách tử, tia X, năng suất phân giải, kỹ thuật toàn ký"),
    chapter="Chapter 11 · Diffraction (optics deck 4, slides 1–30 of 30; printed pages 101–130) · Chương 11 · Nhiễu xạ (bộ slide quang học 4, slide 1–30 trên 30; trang in 101–130)",
    books="Young and Freedman ch. 36 · Halliday ch. 36",
    intro=(r"""This lecture is the diffraction chapter of the optics part (Chapter 4 of the lecturer's optics deck, module 11 of this site). Our slide numbers are 1–30; the deck prints page numbers 101–130 in the corner, so our slide 1 is printed page 101.

- Slides 1–2: course overview and chapter outline.
- Slide 3: what diffraction is; **Fresnel** (near-field) versus **Fraunhofer** (far-field) diffraction.
- Slides 4–7: the single slit and its dark fringes $a\sin\theta=m\lambda$, with Exp. 4.1.
- Slides 8–12: intensity of the single-slit pattern by phasors, the maxima and the width of the pattern, Exp. 4.2 and 4.3.
- Slides 13–15: two slits of finite width (diffraction envelope, missing orders) and $N$ slits (principal maxima of height $N^2I_0$, $N-1$ zeros between them).
- Slides 16–20: the diffraction grating, width of a grating spectrum (Exp. 4.4), spectrographs, chromatic resolving power $R=Nm$.
- Slides 21–24: X-ray diffraction and the Bragg condition $2d\sin\theta=m\lambda$, Exp. 4.5.
- Slides 25–27: circular apertures, the Airy disk and Rayleigh's criterion, Exp. 4.6.
- Slides 28–29: holography; slide 30: closing.

Teaching plan: build the single slit slowly (first the halving argument, then the phasor arc), because every later result is a variation of it. Keep the three look-alike formulas apart on the board: $a\sin\theta=m\lambda$ gives single-slit **minima**, $d\sin\theta=m\lambda$ gives grating **maxima**, and $2d\sin\theta=m\lambda$ is Bragg's law with $\theta$ measured from the crystal planes. Solve the six worked examples at the board with the slide's numbers, insisting on radians in the intensity formula and on the factor 2 between a full width and a distance from the centre. Finish with Rayleigh's criterion and the camera example, which links back to the lens formula of geometric optics.""",
           r"""Bài này là chương nhiễu xạ của phần quang học (Chương 4 trong bộ slide quang học của giảng viên, mô-đun 11 của trang này). Ta đánh số slide 1–30; góc slide in số trang 101–130, nên slide 1 của ta là trang in 101.

- Slide 1–2: tổng quan môn học và dàn ý chương.
- Slide 3: nhiễu xạ là gì; nhiễu xạ **Fresnel** (trường gần) và nhiễu xạ **Fraunhofer** (trường xa).
- Slide 4–7: nhiễu xạ qua khe đơn và vị trí vân tối $a\sin\theta=m\lambda$, kèm Ví dụ 4.1.
- Slide 8–12: cường độ của ảnh nhiễu xạ khe đơn bằng giản đồ vectơ pha, các cực đại và độ rộng ảnh nhiễu xạ, Ví dụ 4.2 và 4.3.
- Slide 13–15: hai khe có độ rộng hữu hạn (đường bao nhiễu xạ, bậc bị khuyết) và $N$ khe (cực đại chính cao $N^2I_0$, có $N-1$ cực tiểu giữa hai cực đại chính).
- Slide 16–20: cách tử nhiễu xạ, bề rộng của phổ cách tử (Ví dụ 4.4), máy quang phổ cách tử, năng suất phân giải $R=Nm$.
- Slide 21–24: nhiễu xạ tia X và điều kiện Bragg $2d\sin\theta=m\lambda$, Ví dụ 4.5.
- Slide 25–27: lỗ tròn, đĩa Airy và tiêu chuẩn Rayleigh, Ví dụ 4.6.
- Slide 28–29: kỹ thuật toàn ký (holography); slide 30: kết thúc.

Kế hoạch giảng: xây dựng khe đơn thật chậm (trước hết là lập luận chia đôi khe, sau đó là cung vectơ pha), vì mọi kết quả về sau đều là biến thể của nó. Trên bảng, tách rõ ba công thức trông giống nhau: $a\sin\theta=m\lambda$ cho **cực tiểu** của khe đơn, $d\sin\theta=m\lambda$ cho **cực đại** của cách tử, còn $2d\sin\theta=m\lambda$ là định luật Bragg với $\theta$ đo từ mặt phẳng mạng tinh thể. Giải sáu ví dụ mẫu trên bảng với số liệu của slide, nhấn mạnh việc dùng radian trong công thức cường độ và thừa số 2 giữa một bề rộng toàn phần và một khoảng cách tính từ tâm. Kết thúc bằng tiêu chuẩn Rayleigh và ví dụ máy ảnh, nối lại với công thức thấu kính của quang hình học."""))

SLIDES = [
S(1, ("Course overview", "Tổng quan môn học"),
  r"""Overview of the optics part of the course. Chapter 4, **Diffraction**, gets 3.0 h of lecture and 2.0 h of exercises. In this table the midterm sits with Chapter 3, so diffraction is examined in the final exam (60% of the grade; attendance 10%, midterm 30%). Reference book: Young and Freedman, 15th edition, chapter 36.""",
  r"""Tổng quan phần quang học của môn. Chương 4, **Nhiễu xạ**, có 3,0 giờ lý thuyết và 2,0 giờ bài tập. Trong bảng này bài kiểm tra giữa kỳ nằm cùng Chương 3, nên nhiễu xạ được thi trong kỳ thi cuối kỳ (60% điểm; chuyên cần 10%, giữa kỳ 30%). Sách tham khảo: Young và Freedman, bản 15, chương 36.""", 1),

S(2, ("Chapter 4 outline and exercise list", "Dàn ý Chương 4 và danh sách bài tập"),
  r"""Outline: 4.1 Fresnel and Fraunhofer diffraction, 4.2 the single slit, 4.3 intensity of the single-slit pattern, 4.4 multiple slits, 4.5 the grating, 4.6 X-ray diffraction, 4.7 circular apertures and resolving power, 4.8 holography. Homework: Young and Freedman ch. 36, problems 1, 6, 8, 14, 15, 19, 21, 26, 31, 33, 36, 37, 39, 42, 43, 44, 45; several exercises on this page are variants of them.""",
  r"""Dàn ý: 4.1 nhiễu xạ Fresnel và Fraunhofer, 4.2 khe đơn, 4.3 cường độ ảnh nhiễu xạ khe đơn, 4.4 nhiều khe, 4.5 cách tử, 4.6 nhiễu xạ tia X, 4.7 lỗ tròn và năng suất phân giải, 4.8 kỹ thuật toàn ký. Bài tập về nhà: Young và Freedman chương 36, các bài 1, 6, 8, 14, 15, 19, 21, 26, 31, 33, 36, 37, 39, 42, 43, 44, 45; nhiều bài tập trên trang này là biến thể của chúng.""", 1),

S(3, ("Diffraction; Fresnel and Fraunhofer diffraction", "Nhiễu xạ; nhiễu xạ Fresnel và Fraunhofer"),
  r"""**Diffraction** is what happens when light meets an edge or an aperture: light bends into the geometric shadow and forms bright and dark fringes. Point at the figure: geometric optics predicts a sharp boundary between light and shadow behind the straightedge, but that is NOT what happens; the razor-blade photograph shows fringes all along the outline, outside the geometric shadow. There is no deep difference between interference and diffraction: both are superpositions of Huygens wavelets; we say diffraction when the wavelets come from a continuous aperture or edge.

Two regimes: **Fresnel** (near-field) diffraction, when the source or the screen is close to the obstacle, and **Fraunhofer** (far-field) diffraction, when they are far enough that all rays from the obstacle to one point of the screen are parallel. In this course we only calculate Fraunhofer patterns. Diffraction is strong when the aperture is not much larger than the wavelength: that is why you hear sound around a door but do not see light around it.""",
  r"""**Nhiễu xạ** là hiện tượng xảy ra khi ánh sáng gặp một mép hoặc một lỗ: ánh sáng bị bẻ cong vào vùng bóng hình học và tạo thành các vân sáng, vân tối. Chỉ vào hình: quang hình học dự đoán một ranh giới sắc nét giữa vùng sáng và vùng tối phía sau mép thẳng, nhưng thực tế KHÔNG như vậy; ảnh chụp lưỡi dao cạo cho thấy các vân chạy dọc theo toàn bộ đường viền, ở bên ngoài bóng hình học. Giữa giao thoa và nhiễu xạ không có khác biệt sâu xa: cả hai đều là sự chồng chất các sóng con Huygens; ta gọi là nhiễu xạ khi các sóng con đến từ một lỗ hoặc một mép liên tục.

Có hai chế độ: nhiễu xạ **Fresnel** (trường gần), khi nguồn hoặc màn ở gần vật cản, và nhiễu xạ **Fraunhofer** (trường xa), khi chúng đủ xa để mọi tia đi từ vật cản tới cùng một điểm trên màn là song song. Trong môn này ta chỉ tính ảnh nhiễu xạ Fraunhofer. Nhiễu xạ mạnh khi kích thước lỗ không lớn hơn bước sóng quá nhiều: vì vậy ta nghe được âm thanh vòng qua cửa nhưng không nhìn thấy ánh sáng vòng qua cửa.""", 2,
  why=(r"""The parallel-ray (Fraunhofer) assumption is what makes every formula of this chapter simple; the ratio $\lambda/a$ decides whether diffraction is noticeable.""",
       r"""Giả thiết tia song song (Fraunhofer) là điều làm cho mọi công thức của chương này trở nên đơn giản; tỉ số $\lambda/a$ quyết định nhiễu xạ có đáng kể hay không."""),
  ex=[E(r"""A doorway is $0.90$ m wide. (a) A $440$ Hz note (speed of sound $343$ m/s) passes through it. Treating the doorway as a single slit, at what angle from the straight-through direction is the first diffraction minimum? (b) Same question for green light, $\lambda=550$ nm. What does the comparison tell you?""",
        r"""Một khung cửa rộng $0{,}90$ m. (a) Một nốt nhạc $440$ Hz (tốc độ âm $343$ m/s) đi qua cửa. Coi khung cửa là một khe đơn, cực tiểu nhiễu xạ thứ nhất nằm ở góc bao nhiêu so với phương truyền thẳng? (b) Cùng câu hỏi với ánh sáng xanh lục, $\lambda=550$ nm. So sánh hai kết quả cho biết điều gì?""",
        r"""(a) $\theta_1\approx60^\circ$; (b) $\theta_1\approx6.1\times10^{-7}$ rad""",
        r"""(a) $\lambda=v/f=343/440=0.780$ m. First minimum: $\sin\theta_1=\lambda/a=0.780/0.90=0.866$, so $\theta_1=60^\circ$: the sound spreads over a wide angle and reaches you around the corner. (b) $\sin\theta_1=550\times10^{-9}/0.90=6.1\times10^{-7}$, so $\theta_1\approx6.1\times10^{-7}$ rad. For light the door is about 1.6 million wavelengths wide, the spreading is invisible, and light seems to travel in straight lines.""",
        r"""(a) $\lambda=v/f=343/440=0{,}780$ m. Cực tiểu thứ nhất: $\sin\theta_1=\lambda/a=0{,}780/0{,}90=0{,}866$, nên $\theta_1=60^\circ$: âm thanh lan ra một góc rộng và tới được chỗ bạn đứng khuất sau góc tường. (b) $\sin\theta_1=550\times10^{-9}/0{,}90=6{,}1\times10^{-7}$, nên $\theta_1\approx6{,}1\times10^{-7}$ rad. Với ánh sáng, cửa rộng khoảng 1,6 triệu bước sóng, độ loe không thể thấy được, và ánh sáng có vẻ truyền thẳng.""",
        chk=["rel(asin(343/440/0.9)*180/pi, 60.0, 1e-2)", "rel(550e-9/0.9, 6.1e-7, 1e-2)"])]),

S(4, ("Diffraction from a single slit", "Nhiễu xạ qua khe đơn"),
  r"""The simplest case: plane monochromatic waves on a long, narrow slit of width $a$. Figure (a): geometric optics would give one bright band exactly as wide as the slit. Figure (b): in reality the beam spreads out in the direction of the narrow width (vertically here), and the screen shows a broad **central bright band**, much wider than the slit, bordered by alternating dark and bright bands whose intensity falls quickly. The narrower the slit, the wider the whole pattern.

Note on the line "85% intensity": it is the share of the transmitted **power** that lands in the central band (Young and Freedman write "about 85%"). Integrating the $\left[\sin(\beta/2)/(\beta/2)\right]^2$ law of slide 9 actually gives about 90% for a slit; 84% is the value for the Airy disk of a round hole (slide 25).""",
  r"""Trường hợp đơn giản nhất: sóng phẳng đơn sắc chiếu vào một khe dài, hẹp có độ rộng $a$. Hình (a): quang hình học sẽ cho một dải sáng duy nhất rộng đúng bằng khe. Hình (b): thực tế chùm sáng loe ra theo phương của bề rộng hẹp (ở đây là phương thẳng đứng), và trên màn có một **dải sáng trung tâm** rộng, rộng hơn khe rất nhiều, hai bên là các dải tối và sáng xen kẽ với cường độ giảm rất nhanh. Khe càng hẹp thì toàn bộ ảnh nhiễu xạ càng rộng.

Lưu ý về dòng "85% intensity": đó là phần **công suất** truyền qua rơi vào dải trung tâm (Young và Freedman viết "khoảng 85%"). Lấy tích phân định luật $\left[\sin(\beta/2)/(\beta/2)\right]^2$ của slide 9 thực ra cho khoảng 90% đối với khe; con số 84% là giá trị của đĩa Airy qua lỗ tròn (slide 25).""", 2),

S(5, ("Fresnel and Fraunhofer geometry for a slit", "Hình học Fresnel và Fraunhofer cho một khe"),
  r"""How we will compute the pattern. (a) Divide the slit into many thin strips parallel to its long side; each strip is a source of Huygens wavelets. (b) If the screen is close (**Fresnel**), the rays from the different strips to a point $P$ are not parallel and the geometry is hard. (c) If the screen is far (**Fraunhofer**), the rays to $P$ are practically parallel, all leaving at the same angle $\theta$. (d) In the laboratory a converging lens does the same job: parallel rays at angle $\theta$ meet at one point $P$ of its focal plane, so the Fraunhofer pattern appears on a screen at distance $f$. From now on every formula assumes parallel rays.""",
  r"""Cách ta sẽ tính ảnh nhiễu xạ. (a) Chia khe thành nhiều dải mỏng song song với cạnh dài; mỗi dải là một nguồn sóng con Huygens. (b) Nếu màn ở gần (**Fresnel**), các tia đi từ các dải khác nhau tới điểm $P$ không song song và hình học rất phức tạp. (c) Nếu màn ở xa (**Fraunhofer**), các tia tới $P$ gần như song song, cùng đi ra dưới một góc $\theta$. (d) Trong phòng thí nghiệm, một thấu kính hội tụ làm cùng việc đó: các tia song song nghiêng góc $\theta$ hội tụ tại một điểm $P$ trên mặt phẳng tiêu, nên ảnh nhiễu xạ Fraunhofer hiện trên màn đặt cách thấu kính một khoảng $f$. Từ đây trở đi mọi công thức đều giả thiết tia song song.""", 2),

S(6, ("Single slit: locating the dark fringes", "Khe đơn: xác định vị trí vân tối"),
  r"""Split the slit into a top half and a bottom half (the slide says "divide the screen into half"; it means the **slit**). Pair a strip just below the top edge with a strip just below the centre: they are $a/2$ apart, so their path difference to $P$ is $(a/2)\sin\theta$ (figure (b)). If $(a/2)\sin\theta=\lambda/2$ this pair cancels, and so does every other pair (each top-half strip with its partner $a/2$ lower): $P$ is dark. Dividing the slit into 4, 6, ... equal parts gives the general rule
$$a\sin\theta=m\lambda,\qquad m=\pm1,\pm2,\pm3,\dots$$
$m=0$ is excluded: $\theta=0$ is the bright centre. For small angles $\sin\theta\approx\tan\theta=y/x$, so the dark fringes are at $y_m=x\,m\lambda/a$, equally spaced by $x\lambda/a$; the central bright fringe is twice as wide, $2x\lambda/a$. Classic trap: this formula looks like the double-slit bright-fringe formula $d\sin\theta=m\lambda$, but here $a$ is the slit **width** and the fringes are **dark**.""",
  r"""Chia khe thành nửa trên và nửa dưới (slide viết "divide the screen into half"; ý là chia **khe**, không phải màn). Ghép cặp một dải ngay dưới mép trên với một dải ngay dưới tâm khe: chúng cách nhau $a/2$, nên hiệu đường đi của chúng tới $P$ là $(a/2)\sin\theta$ (hình (b)). Nếu $(a/2)\sin\theta=\lambda/2$ thì cặp này triệt tiêu nhau, và mọi cặp khác cũng vậy (mỗi dải ở nửa trên với dải tương ứng thấp hơn $a/2$): $P$ là điểm tối. Chia khe thành 4, 6, ... phần bằng nhau ta được quy tắc tổng quát
$$a\sin\theta=m\lambda,\qquad m=\pm1,\pm2,\pm3,\dots$$
Loại $m=0$: $\theta=0$ là tâm sáng. Với góc nhỏ $\sin\theta\approx\tan\theta=y/x$, nên vân tối nằm ở $y_m=x\,m\lambda/a$, cách đều nhau một khoảng $x\lambda/a$; vân sáng trung tâm rộng gấp đôi, $2x\lambda/a$. Bẫy kinh điển: công thức này trông giống công thức vân sáng của hai khe $d\sin\theta=m\lambda$, nhưng ở đây $a$ là **độ rộng** khe và các vân là vân **tối**.""", 3,
  why=(r"""Slit width from a measured fringe pattern (or wavelength from a known slit) is the most common diffraction question in the final exam.""",
       r"""Tìm độ rộng khe từ ảnh nhiễu xạ đo được (hoặc bước sóng từ một khe đã biết) là dạng câu hỏi nhiễu xạ phổ biến nhất trong đề thi cuối kỳ."""),
  ex=[E(r"""Light from a distant source falls on a slit $0.600$ mm wide. On a screen $2.00$ m away, the distance from the centre of the central maximum to the first minimum is $1.80$ mm. Find the wavelength (cf. Young and Freedman ch. 36, problem 1, numbers changed).""",
        r"""Ánh sáng từ một nguồn ở xa chiếu vào một khe rộng $0{,}600$ mm. Trên màn cách khe $2{,}00$ m, khoảng cách từ tâm cực đại trung tâm tới cực tiểu thứ nhất là $1{,}80$ mm. Tìm bước sóng (tham khảo Young và Freedman chương 36, bài 1, đã đổi số liệu).""",
        r"""$\lambda=540$ nm""",
        r"""First minimum, $m=1$, small angle: $y_1=x\lambda/a$, so $\lambda=a\,y_1/x=(0.600\times10^{-3})(1.80\times10^{-3})/2.00=5.40\times10^{-7}$ m $=540$ nm. Check: $\theta_1=y_1/x=9\times10^{-4}$ rad is small, so the approximation is fine.""",
        r"""Cực tiểu thứ nhất, $m=1$, góc nhỏ: $y_1=x\lambda/a$, nên $\lambda=a\,y_1/x=(0{,}600\times10^{-3})(1{,}80\times10^{-3})/2{,}00=5{,}40\times10^{-7}$ m $=540$ nm. Kiểm tra: $\theta_1=y_1/x=9\times10^{-4}$ rad là nhỏ, nên phép gần đúng hợp lệ.""",
        chk="rel(0.6e-3*1.8e-3/2.0, 540e-9, 1e-3)")]),

S(7, ("Exp. 4.1: width of a slit from its pattern", "Ví dụ 4.1: độ rộng khe từ ảnh nhiễu xạ"),
  r"""Data: $\lambda=633$ nm, $x=6.0$ m, and $32$ mm between the first minima on **either side** of the centre.

- Step 1: those minima are $m=+1$ and $m=-1$, so the distance from the centre to one first minimum is $y_1=32/2=16$ mm (the most common mistake is to use 32 mm).
- Step 2: $y_1=x\lambda/a$ gives $a=\dfrac{x\lambda}{y_1}=\dfrac{6.0\times633\times10^{-9}}{16\times10^{-3}}=2.4\times10^{-4}$ m $=0.24$ mm.
- Step 3, check the approximation: $\theta_1=y_1/x=2.7\times10^{-3}$ rad, very small.

The photograph on the right is a real single-slit pattern with the dark fringes $m=\pm1,\pm2,\pm3$ labelled; note how much wider the bright centre is than the other bright bands.""",
  r"""Số liệu: $\lambda=633$ nm, $x=6{,}0$ m, và $32$ mm giữa hai cực tiểu thứ nhất ở **hai bên** tâm.

- Bước 1: hai cực tiểu đó ứng với $m=+1$ và $m=-1$, nên khoảng cách từ tâm tới một cực tiểu thứ nhất là $y_1=32/2=16$ mm (lỗi hay gặp nhất là dùng luôn 32 mm).
- Bước 2: $y_1=x\lambda/a$ cho $a=\dfrac{x\lambda}{y_1}=\dfrac{6{,}0\times633\times10^{-9}}{16\times10^{-3}}=2{,}4\times10^{-4}$ m $=0{,}24$ mm.
- Bước 3, kiểm tra phép gần đúng: $\theta_1=y_1/x=2{,}7\times10^{-3}$ rad, rất nhỏ.

Ảnh chụp bên phải là ảnh nhiễu xạ khe đơn thật, có đánh dấu các vân tối $m=\pm1,\pm2,\pm3$; chú ý vân sáng trung tâm rộng hơn hẳn các vân sáng khác.""", 3,
  why=(r"""This set-up (laser, slit, far screen) is reused in Exp. 4.3 and in most exam problems; the factor 2 between the full distance and $y_1$ is the classic lost mark.""",
       r"""Bố trí này (laser, khe, màn ở xa) được dùng lại ở Ví dụ 4.3 và trong hầu hết bài thi; thừa số 2 giữa khoảng cách toàn phần và $y_1$ là chỗ mất điểm kinh điển."""),
  ex=[E(r"""A thin hair diffracts light like a slit of the same width. A $650$ nm laser beam hits a hair; on a screen $1.50$ m away the first dark fringes on either side of the central bright spot are $4.80$ cm apart. How thick is the hair? (cf. Young and Freedman ch. 36, problem 45, numbers changed)""",
        r"""Một sợi tóc mảnh gây nhiễu xạ giống như một khe có cùng độ rộng. Chùm laser $650$ nm chiếu vào sợi tóc; trên màn cách $1{,}50$ m, hai vân tối thứ nhất ở hai bên vệt sáng trung tâm cách nhau $4{,}80$ cm. Sợi tóc dày bao nhiêu? (tham khảo Young và Freedman chương 36, bài 45, đã đổi số liệu)""",
        r"""$a\approx4.06\times10^{-5}$ m $\approx41\ \mu\text{m}$""",
        r"""$y_1=4.80/2=2.40$ cm. $a=x\lambda/y_1=1.50\times650\times10^{-9}/0.0240=4.06\times10^{-5}$ m, about $41\ \mu\text{m}$, a typical hair. ($\theta_1=0.016$ rad, so the small-angle formula is fine.)""",
        r"""$y_1=4{,}80/2=2{,}40$ cm. $a=x\lambda/y_1=1{,}50\times650\times10^{-9}/0{,}0240=4{,}06\times10^{-5}$ m, khoảng $41\ \mu\text{m}$, đúng cỡ một sợi tóc. ($\theta_1=0{,}016$ rad, nên công thức góc nhỏ dùng được.)""",
        chk="rel(1.5*650e-9/0.024, 4.06e-5, 2e-3)")]),

S(8, ("Intensity: the phasor picture", "Cường độ: giản đồ vectơ pha"),
  r"""To get the **intensity** at every angle, not only the zeros, we add the fields with **phasors**, as for two slits in the interference chapter. Divide the slit into many strips; each gives at $P$ a small phasor of the same length. At the centre $O$ ($\theta=0$) all paths are equal, the phasors are in phase and line up: the resultant has its maximum length $E_0$. Slightly off centre each strip lags its neighbour by the same small phase, so each phasor turns by the same small angle; $\beta$ is the total phase difference between the first and the last phasor (the top and bottom edges of the slit). With infinitely many strips the chain of phasors becomes an **arc of a circle** of length $E_0$, and the field at $P$ is the chord $E_P$ (right-hand figure).""",
  r"""Để có **cường độ** tại mọi góc, chứ không chỉ các điểm bằng không, ta cộng các trường bằng **vectơ pha** (phasor), giống như với hai khe ở chương giao thoa. Chia khe thành nhiều dải; mỗi dải cho tại $P$ một vectơ pha nhỏ có cùng độ dài. Tại tâm $O$ ($\theta=0$) mọi đường đi bằng nhau, các vectơ pha cùng pha và nối thành một đường thẳng: tổng có độ dài cực đại $E_0$. Hơi lệch khỏi tâm, mỗi dải chậm pha hơn dải bên cạnh một lượng nhỏ như nhau, nên mỗi vectơ pha quay thêm cùng một góc nhỏ; $\beta$ là hiệu pha tổng giữa vectơ pha đầu tiên và cuối cùng (mép trên và mép dưới của khe). Với vô số dải, chuỗi vectơ pha trở thành một **cung tròn** có độ dài $E_0$, và trường tại $P$ là dây cung $E_P$ (hình bên phải).""", 2),

S(9, ("Single-slit intensity formula", "Công thức cường độ nhiễu xạ khe đơn"),
  r"""Geometry of the arc (figure): the arc has length $E_0$ and turns through the angle $\beta$, so its radius is $E_0/\beta$, and the chord is $2\cdot\frac{E_0}{\beta}\sin\frac{\beta}{2}$. Hence
$$E_P=E_0\frac{\sin(\beta/2)}{\beta/2},\qquad I=I_0\left[\frac{\sin(\beta/2)}{\beta/2}\right]^2 .$$
The phase difference between the top and bottom of the slit is $2\pi/\lambda$ times their path difference $a\sin\theta$: $\beta=\frac{2\pi}{\lambda}a\sin\theta$. Zeros: $\sin(\beta/2)=0$ with $\beta\ne0$, i.e. $\beta/2=m\pi$, which is again $a\sin\theta=m\lambda$ (slide 6). At $\beta=0$ the formula reads $0/0$; its limit is $I=I_0$. The graph shows how fast the side maxima fall: $0.0472I_0$, $0.0165I_0$, $0.0083I_0$; the water-wave photo shows the same spreading behind a small gap.

Warnings: compute $\beta$ in **radians**. Halliday writes $\alpha=\pi a\sin\theta/\lambda$ (our $\beta/2$) and $I=I_0(\sin\alpha/\alpha)^2$: the same law with a different letter, so check which convention a formula sheet uses.""",
  r"""Hình học của cung (hình vẽ): cung có độ dài $E_0$ và quay một góc $\beta$, nên bán kính là $E_0/\beta$, và dây cung bằng $2\cdot\frac{E_0}{\beta}\sin\frac{\beta}{2}$. Do đó
$$E_P=E_0\frac{\sin(\beta/2)}{\beta/2},\qquad I=I_0\left[\frac{\sin(\beta/2)}{\beta/2}\right]^2 .$$
Hiệu pha giữa mép trên và mép dưới của khe bằng $2\pi/\lambda$ nhân với hiệu đường đi $a\sin\theta$: $\beta=\frac{2\pi}{\lambda}a\sin\theta$. Điểm bằng không: $\sin(\beta/2)=0$ với $\beta\ne0$, tức $\beta/2=m\pi$, lại chính là $a\sin\theta=m\lambda$ (slide 6). Tại $\beta=0$ công thức có dạng $0/0$; giới hạn của nó là $I=I_0$. Đồ thị cho thấy các cực đại phụ giảm nhanh thế nào: $0{,}0472I_0$, $0{,}0165I_0$, $0{,}0083I_0$; ảnh sóng nước cho thấy cùng sự loe sóng phía sau một khe nhỏ.

Cảnh báo: tính $\beta$ bằng **radian**. Sách Halliday viết $\alpha=\pi a\sin\theta/\lambda$ (tức $\beta/2$ của ta) và $I=I_0(\sin\alpha/\alpha)^2$: cùng một định luật, chỉ khác ký hiệu, nên hãy kiểm tra bảng công thức dùng quy ước nào.""", 3,
  why=(r"""The intensity formula is used directly in "intensity at a point" exam questions (Exp. 4.2, 4.3); mixing up $\beta$ and $\beta/2$, or using degrees, are the usual errors.""",
       r"""Công thức cường độ được dùng trực tiếp trong các câu thi dạng "cường độ tại một điểm" (Ví dụ 4.2, 4.3); nhầm $\beta$ với $\beta/2$, hoặc dùng độ thay vì radian, là các lỗi thường gặp."""),
  ex=[E(r"""At a point of a single-slit pattern the path difference between the two edges of the slit is $\lambda/2$. (a) What is $\beta$? (b) What is $I/I_0$? (c) Is this point inside the central maximum?""",
        r"""Tại một điểm của ảnh nhiễu xạ khe đơn, hiệu đường đi giữa hai mép khe là $\lambda/2$. (a) $\beta$ bằng bao nhiêu? (b) $I/I_0$ bằng bao nhiêu? (c) Điểm này có nằm trong cực đại trung tâm không?""",
        (r"""(a) $\beta=\pi$; (b) $I=4I_0/\pi^2\approx0.405\,I_0$; (c) yes""", r"""(a) $\beta=\pi$; (b) $I=4I_0/\pi^2\approx0{,}405\,I_0$; (c) có"""),
        r"""(a) $\beta=\frac{2\pi}{\lambda}\cdot\frac{\lambda}{2}=\pi$. (b) $\beta/2=\pi/2$ and $\sin(\pi/2)=1$, so $I=I_0\left(\frac{1}{\pi/2}\right)^2=\frac{4}{\pi^2}I_0=0.405I_0$. (c) The first zero needs a path difference of $\lambda$, so this point lies halfway (in $\sin\theta$) between the centre and the first minimum, on the slope of the central peak.""",
        r"""(a) $\beta=\frac{2\pi}{\lambda}\cdot\frac{\lambda}{2}=\pi$. (b) $\beta/2=\pi/2$ và $\sin(\pi/2)=1$, nên $I=I_0\left(\frac{1}{\pi/2}\right)^2=\frac{4}{\pi^2}I_0=0{,}405I_0$. (c) Điểm bằng không đầu tiên cần hiệu đường đi bằng $\lambda$, nên điểm này nằm ở giữa (theo $\sin\theta$) tâm và cực tiểu thứ nhất, trên sườn của đỉnh trung tâm.""",
        chk="rel((sin(pi/2)/(pi/2))**2, 0.405, 2e-3)")]),

S(10, ("Maxima and width of the single-slit pattern", "Cực đại và độ rộng của ảnh nhiễu xạ khe đơn"),
  r"""The side maxima lie roughly halfway between zeros, at $\beta/2\approx(m+\tfrac12)\pi$, $m=1,2,3,\dots$, where $\sin^2(\beta/2)=1$, so
$$I_m\approx\frac{I_0}{(m+\frac12)^2\pi^2}.$$
Note: the slide writes "=", but this is an **approximation**: it gives $0.0450I_0$, $0.0162I_0$, $0.0083I_0$, while the exact peaks (from $\tan(\beta/2)=\beta/2$) are $0.0472I_0$, $0.0165I_0$, $0.0083I_0$; and $m=0$ is not a peak.

Width of the pattern: the first zero is at $\beta/2=\pi$, i.e. $\sin\theta_1=\lambda/a$, and for $\lambda\ll a$ (so $\theta\ll1$ rad, which is what "$\theta\ll$" on the slide means) $\theta_1=\lambda/a$. The three graphs: for $a=\lambda$ the first zero would be at $90^\circ$, so there is only one broad maximum; for $a=5\lambda$, $\theta_1=\arcsin0.2=11.5^\circ$; for $a=8\lambda$, $\theta_1=7.2^\circ$. The wider the slit (or the shorter the wavelength), the narrower and sharper the central peak.""",
  r"""Các cực đại phụ nằm gần chính giữa hai điểm bằng không, tại $\beta/2\approx(m+\tfrac12)\pi$, $m=1,2,3,\dots$, nơi $\sin^2(\beta/2)=1$, nên
$$I_m\approx\frac{I_0}{(m+\frac12)^2\pi^2}.$$
Lưu ý: slide viết dấu "=", nhưng đây là **công thức gần đúng**: nó cho $0{,}0450I_0$, $0{,}0162I_0$, $0{,}0083I_0$, trong khi các đỉnh chính xác (từ $\tan(\beta/2)=\beta/2$) là $0{,}0472I_0$, $0{,}0165I_0$, $0{,}0083I_0$; và $m=0$ không phải là một đỉnh.

Độ rộng ảnh nhiễu xạ: điểm bằng không đầu tiên ở $\beta/2=\pi$, tức $\sin\theta_1=\lambda/a$, và khi $\lambda\ll a$ (nên $\theta\ll1$ rad, đó là ý của "$\theta\ll$" trên slide) thì $\theta_1=\lambda/a$. Ba đồ thị: với $a=\lambda$ điểm bằng không đầu tiên sẽ ở $90^\circ$, nên chỉ có một cực đại rộng duy nhất; với $a=5\lambda$, $\theta_1=\arcsin0{,}2=11{,}5^\circ$; với $a=8\lambda$, $\theta_1=7{,}2^\circ$. Khe càng rộng (hoặc bước sóng càng ngắn) thì đỉnh trung tâm càng hẹp và nhọn.""", 3,
  why=(r"""$\theta_1=\lambda/a$ is the order of magnitude of all diffraction spreading (it returns as $1.22\lambda/D$ for lenses); $I_1/I_0\approx0.047$ explains why usually only the central band is visible.""",
       r"""$\theta_1=\lambda/a$ là bậc độ lớn của mọi sự loe do nhiễu xạ (nó xuất hiện lại dưới dạng $1{,}22\lambda/D$ cho thấu kính); $I_1/I_0\approx0{,}047$ giải thích vì sao thường chỉ thấy rõ dải trung tâm."""),
  ex=[E(r"""Find the exact position and intensity of the first side maximum of a single slit by solving $\tan u=u$ with $u=\beta/2$ (start near $u=1.43\pi$). Compare with the approximate formula of the slide.""",
        r"""Tìm vị trí và cường độ chính xác của cực đại phụ thứ nhất của khe đơn bằng cách giải $\tan u=u$ với $u=\beta/2$ (bắt đầu gần $u=1{,}43\pi$). So sánh với công thức gần đúng trên slide.""",
        (r"""$u=4.493$ rad $=1.430\pi$, $I_1=0.0472I_0$ (approximation: $0.0450I_0$)""", r"""$u=4{,}493$ rad $=1{,}430\pi$, $I_1=0{,}0472I_0$ (gần đúng: $0{,}0450I_0$)"""),
        r"""Setting $\frac{d}{du}\left(\frac{\sin u}{u}\right)^2=0$ gives $u\cos u-\sin u=0$, i.e. $\tan u=u$. Numerically $u=4.493$ rad $=1.430\pi$. Then $I_1=I_0(\sin4.493/4.493)^2=0.0472I_0$. The slide's formula uses $u=1.5\pi$: $I_0/(1.5\pi)^2=0.0450I_0$, about 5% too low.""",
        r"""Cho $\frac{d}{du}\left(\frac{\sin u}{u}\right)^2=0$ ta được $u\cos u-\sin u=0$, tức $\tan u=u$. Giải số: $u=4{,}493$ rad $=1{,}430\pi$. Khi đó $I_1=I_0(\sin4{,}493/4{,}493)^2=0{,}0472I_0$. Công thức trên slide dùng $u=1{,}5\pi$: $I_0/(1{,}5\pi)^2=0{,}0450I_0$, thấp hơn khoảng 5%.""",
        chk=["rel(nsolve(tan(x) - x, x, 4.49), 4.493, 1e-3)",
             "rel((sin(nsolve(tan(x) - x, x, 4.49))/nsolve(tan(x) - x, x, 4.49))**2, 0.0472, 2e-3)",
             "rel(1/(1.5*pi)**2, 0.0450, 2e-3)"]),
      E(r"""Light from a distant source passes through a slit; on a screen $2.50$ m away the central maximum is $6.00$ mm wide (between the two first minima). Find the slit width for (a) $\lambda=500$ nm, (b) $\lambda=0.500$ nm (X-rays). (cf. Young and Freedman ch. 36, problem 8)""",
        r"""Ánh sáng từ một nguồn ở xa đi qua một khe; trên màn cách $2{,}50$ m, cực đại trung tâm rộng $6{,}00$ mm (giữa hai cực tiểu thứ nhất). Tìm độ rộng khe khi (a) $\lambda=500$ nm, (b) $\lambda=0{,}500$ nm (tia X). (tham khảo Young và Freedman chương 36, bài 8)""",
        r"""(a) $a=4.17\times10^{-4}$ m; (b) $a=4.17\times10^{-7}$ m""",
        r"""Full width $w=2y_1=2x\lambda/a$, so $a=2x\lambda/w$. (a) $a=2(2.50)(500\times10^{-9})/(6.00\times10^{-3})=4.17\times10^{-4}$ m. (b) The wavelength is 1000 times smaller, so $a=4.17\times10^{-7}$ m: to get the same pattern with X-rays the slit must be 1000 times narrower.""",
        r"""Bề rộng toàn phần $w=2y_1=2x\lambda/a$, nên $a=2x\lambda/w$. (a) $a=2(2{,}50)(500\times10^{-9})/(6{,}00\times10^{-3})=4{,}17\times10^{-4}$ m. (b) Bước sóng nhỏ hơn 1000 lần, nên $a=4{,}17\times10^{-7}$ m: muốn có cùng ảnh nhiễu xạ với tia X thì khe phải hẹp hơn 1000 lần.""",
        chk=["rel(2*2.5*500e-9/6e-3, 4.17e-4, 2e-3)", "rel(2*2.5*0.5e-9/6e-3, 4.17e-7, 2e-3)"])]),

S(11, ("Exp. 4.2: intensity from a phase difference", "Ví dụ 4.2: cường độ từ hiệu pha"),
  r"""(a) "A 66-radian phase difference between wavelets from the two edges" is exactly $\beta=66$ rad, so $\beta/2=33$ rad. With the calculator in **radians**, $\sin33=0.99991$, and
$$I=I_0\left(\frac{0.99991}{33}\right)^2=9.2\times10^{-4}I_0 .$$
Remark: $33\approx10.5\pi=32.99$, so this point sits almost exactly on the 10th side maximum, and the approximate formula of slide 10 agrees: $I_0/(10.5\pi)^2=9.2\times10^{-4}I_0$.

(b) From $\beta=\frac{2\pi}{\lambda}a\sin\theta$:
$$\frac{a}{\lambda}=\frac{\beta}{2\pi\sin\theta}=\frac{66}{2\pi\sin7.0^\circ}=\frac{66}{0.766}=86 .$$
The slit is 86 wavelengths wide. Mistake to avoid: $\sin33$ in degree mode gives $0.545$ and a completely wrong intensity.""",
  r"""(a) "Hiệu pha 66 radian giữa các sóng con từ hai mép khe" chính là $\beta=66$ rad, nên $\beta/2=33$ rad. Với máy tính để ở chế độ **radian**, $\sin33=0{,}99991$, và
$$I=I_0\left(\frac{0{,}99991}{33}\right)^2=9{,}2\times10^{-4}I_0 .$$
Nhận xét: $33\approx10{,}5\pi=32{,}99$, nên điểm này gần như trùng cực đại phụ thứ 10, và công thức gần đúng của slide 10 cho cùng kết quả: $I_0/(10{,}5\pi)^2=9{,}2\times10^{-4}I_0$.

(b) Từ $\beta=\frac{2\pi}{\lambda}a\sin\theta$:
$$\frac{a}{\lambda}=\frac{\beta}{2\pi\sin\theta}=\frac{66}{2\pi\sin7{,}0^\circ}=\frac{66}{0{,}766}=86 .$$
Khe rộng 86 bước sóng. Lỗi cần tránh: tính $\sin33$ ở chế độ độ cho $0{,}545$ và một cường độ sai hoàn toàn.""", 3,
  why=(r"""It trains the two links students mix up: phase difference to $\beta$, and angle to $a/\lambda$.""",
       r"""Ví dụ này luyện hai mối liên hệ sinh viên hay nhầm: từ hiệu pha ra $\beta$, và từ góc ra $a/\lambda$."""),
  ex=[E(r"""A slit is $20$ wavelengths wide ($a=20\lambda$). At $\theta=3.0^\circ$ from the centre of the pattern, find (a) the phase difference $\beta$ between the edges of the slit, (b) $I/I_0$.""",
        r"""Một khe rộng $20$ bước sóng ($a=20\lambda$). Tại $\theta=3{,}0^\circ$ so với tâm ảnh nhiễu xạ, tìm (a) hiệu pha $\beta$ giữa hai mép khe, (b) $I/I_0$.""",
        r"""(a) $\beta=6.58$ rad; (b) $I\approx2.0\times10^{-3}I_0$""",
        r"""(a) $\beta=2\pi(a/\lambda)\sin\theta=2\pi(20)(0.0523)=6.58$ rad. (b) $\beta/2=3.29$ rad, $\sin3.29=-0.146$, $I=I_0(-0.146/3.29)^2=1.98\times10^{-3}I_0$. The point is just beyond the first zero ($\beta/2=\pi=3.14$), in the dark gap before the first side maximum.""",
        r"""(a) $\beta=2\pi(a/\lambda)\sin\theta=2\pi(20)(0{,}0523)=6{,}58$ rad. (b) $\beta/2=3{,}29$ rad, $\sin3{,}29=-0{,}146$, $I=I_0(-0{,}146/3{,}29)^2=1{,}98\times10^{-3}I_0$. Điểm này nằm ngay sau điểm bằng không đầu tiên ($\beta/2=\pi=3{,}14$), trong vùng tối trước cực đại phụ thứ nhất.""",
        chk=["rel(2*pi*20*sin(3*pi/180), 6.58, 1e-3)",
             "rel((sin(pi*20*sin(3*pi/180))/(pi*20*sin(3*pi/180)))**2, 1.98e-3, 1e-2)"])]),

S(12, ("Exp. 4.3: intensity at a point on the screen", "Ví dụ 4.3: cường độ tại một điểm trên màn"),
  r"""Same set-up as Exp. 4.1 ($a=2.4\times10^{-4}$ m, $\lambda=633$ nm, $x=6.0$ m); we want $I$ at $y=3.0$ mm.

- Step 1, angle: $\sin\theta\approx\tan\theta=y/x=3.0\times10^{-3}/6.0=5.0\times10^{-4}$.
- Step 2, half phase: $\dfrac{\beta}{2}=\dfrac{\pi a\sin\theta}{\lambda}=\dfrac{\pi(2.4\times10^{-4})(5.0\times10^{-4})}{633\times10^{-9}}=0.596$ rad.
- Step 3: $\sin0.596=0.561$, ratio $0.561/0.596=0.942$, squared: $I=0.89I_0$.

Sanity check: the first minimum is at $16$ mm and $3$ mm is less than a fifth of that, so we are still near the top of the central peak. Shortcut: $\beta/2=\pi\,y/y_1=\pi\cdot3/16=0.589$ rad gives the same $0.89I_0$.""",
  r"""Cùng bố trí như Ví dụ 4.1 ($a=2{,}4\times10^{-4}$ m, $\lambda=633$ nm, $x=6{,}0$ m); cần tìm $I$ tại $y=3{,}0$ mm.

- Bước 1, góc: $\sin\theta\approx\tan\theta=y/x=3{,}0\times10^{-3}/6{,}0=5{,}0\times10^{-4}$.
- Bước 2, nửa hiệu pha: $\dfrac{\beta}{2}=\dfrac{\pi a\sin\theta}{\lambda}=\dfrac{\pi(2{,}4\times10^{-4})(5{,}0\times10^{-4})}{633\times10^{-9}}=0{,}596$ rad.
- Bước 3: $\sin0{,}596=0{,}561$, tỉ số $0{,}561/0{,}596=0{,}942$, bình phương: $I=0{,}89I_0$.

Kiểm tra hợp lý: cực tiểu thứ nhất ở $16$ mm, và $3$ mm chưa tới một phần năm khoảng đó, nên ta vẫn ở gần đỉnh của cực đại trung tâm. Cách nhanh: $\beta/2=\pi\,y/y_1=\pi\cdot3/16=0{,}589$ rad cho cùng kết quả $0{,}89I_0$.""", 3,
  why=(r"""The three-step routine (angle, $\beta/2$ in radians, square of $\sin u/u$) is exactly what an exam asks for "intensity at a point".""",
       r"""Quy trình ba bước (góc, $\beta/2$ theo radian, bình phương của $\sin u/u$) đúng là điều đề thi yêu cầu ở dạng "cường độ tại một điểm"."""),
  ex=[E(r"""Light of wavelength $600$ nm passes through a slit $0.400$ mm wide; the screen is $2.50$ m away. (a) Where is the first minimum? (b) What is $I/I_0$ at $1.50$ mm from the centre? (cf. Young and Freedman ch. 36, problem 14, numbers changed)""",
        r"""Ánh sáng bước sóng $600$ nm đi qua một khe rộng $0{,}400$ mm; màn cách khe $2{,}50$ m. (a) Cực tiểu thứ nhất ở đâu? (b) $I/I_0$ bằng bao nhiêu tại điểm cách tâm $1{,}50$ mm? (tham khảo Young và Freedman chương 36, bài 14, đã đổi số liệu)""",
        r"""(a) $y_1=3.75$ mm; (b) $I=0.573I_0$""",
        r"""(a) $y_1=x\lambda/a=2.50\times600\times10^{-9}/(0.400\times10^{-3})=3.75\times10^{-3}$ m. (b) $\beta/2=\pi a y/(\lambda x)=\pi(0.400\times10^{-3})(1.50\times10^{-3})/(600\times10^{-9}\times2.50)=0.400\pi=1.257$ rad (shortcut: $\pi y/y_1=\pi\cdot1.50/3.75$). $\sin1.257=0.951$, $0.951/1.257=0.757$, $I=0.573I_0$.""",
        r"""(a) $y_1=x\lambda/a=2{,}50\times600\times10^{-9}/(0{,}400\times10^{-3})=3{,}75\times10^{-3}$ m. (b) $\beta/2=\pi a y/(\lambda x)=\pi(0{,}400\times10^{-3})(1{,}50\times10^{-3})/(600\times10^{-9}\times2{,}50)=0{,}400\pi=1{,}257$ rad (cách nhanh: $\pi y/y_1=\pi\cdot1{,}50/3{,}75$). $\sin1{,}257=0{,}951$, $0{,}951/1{,}257=0{,}757$, $I=0{,}573I_0$.""",
        chk=["rel(2.5*600e-9/0.4e-3, 3.75e-3, 1e-3)",
             "rel((sin(pi*0.4e-3*1.5e-3/(600e-9*2.5))/(pi*0.4e-3*1.5e-3/(600e-9*2.5)))**2, 0.573, 2e-3)"])]),

S(13, ("Two slits of finite width", "Hai khe có độ rộng hữu hạn"),
  r"""Real double slits have slits of finite width $a$ with centre spacing $d$. Each slit produces the single-slit amplitude and the two slits interfere, so the intensity is the product
$$I=I_0\cos^2\frac{\phi}{2}\left[\frac{\sin(\beta/2)}{\beta/2}\right]^2,\qquad \phi=\frac{2\pi d}{\lambda}\sin\theta,\qquad \beta=\frac{2\pi a}{\lambda}\sin\theta .$$
The $\cos^2$ factor gives the narrow interference fringes (bottom-left graph, maxima at $d\sin\theta=m_i\lambda$); the single-slit factor is the **envelope** (top graph, zeros at $a\sin\theta=m_d\lambda$). Bottom right: the product. When an interference maximum falls on a zero of the envelope it disappears: $m_i=m_d\,d/a$. For $d=4a$ the orders $m_i=\pm4,\pm8,\dots$ are **missing** (photo), and the central envelope contains $m_i=0,\pm1,\pm2,\pm3$, that is $2d/a-1=7$ fringes.""",
  r"""Hai khe thực có độ rộng hữu hạn $a$ và khoảng cách giữa tâm hai khe là $d$. Mỗi khe cho biên độ của nhiễu xạ khe đơn và hai khe giao thoa với nhau, nên cường độ là tích
$$I=I_0\cos^2\frac{\phi}{2}\left[\frac{\sin(\beta/2)}{\beta/2}\right]^2,\qquad \phi=\frac{2\pi d}{\lambda}\sin\theta,\qquad \beta=\frac{2\pi a}{\lambda}\sin\theta .$$
Thừa số $\cos^2$ cho các vân giao thoa hẹp (đồ thị dưới bên trái, cực đại tại $d\sin\theta=m_i\lambda$); thừa số khe đơn là **đường bao** (đồ thị trên, điểm bằng không tại $a\sin\theta=m_d\lambda$). Dưới bên phải: tích của hai thừa số. Khi một cực đại giao thoa rơi đúng vào điểm bằng không của đường bao thì nó biến mất: $m_i=m_d\,d/a$. Với $d=4a$ các bậc $m_i=\pm4,\pm8,\dots$ bị **khuyết** (ảnh chụp), và đường bao trung tâm chứa $m_i=0,\pm1,\pm2,\pm3$, tức $2d/a-1=7$ vân.""", 3,
  why=(r"""Counting fringes inside the central diffraction peak and finding missing orders is a standard final-exam question; do not confuse $d$ (spacing) with $a$ (width).""",
       r"""Đếm số vân trong cực đại nhiễu xạ trung tâm và tìm các bậc bị khuyết là câu hỏi quen thuộc của đề cuối kỳ; đừng nhầm $d$ (khoảng cách khe) với $a$ (độ rộng khe)."""),
  ex=[E(r"""Two slits of width $a=0.200$ mm have centre spacing $d=0.600$ mm. In terms of the central intensity $I_0$, find the intensity at the first-, second- and third-order interference maxima. Does the answer depend on $\lambda$? (cf. Young and Freedman ch. 36, problem 21, numbers changed)""",
        r"""Hai khe rộng $a=0{,}200$ mm, khoảng cách tâm $d=0{,}600$ mm. Theo cường độ trung tâm $I_0$, tìm cường độ tại các cực đại giao thoa bậc một, bậc hai và bậc ba. Kết quả có phụ thuộc $\lambda$ không? (tham khảo Young và Freedman chương 36, bài 21, đã đổi số liệu)""",
        (r"""$0.684I_0$, $0.171I_0$, $0$ (missing); independent of $\lambda$""", r"""$0{,}684I_0$, $0{,}171I_0$, $0$ (bậc bị khuyết); không phụ thuộc $\lambda$"""),
        r"""At an interference maximum $d\sin\theta=m\lambda$, so $\cos^2(\phi/2)=1$ and $\beta/2=\pi a\sin\theta/\lambda=\pi m\,a/d=m\pi/3$. $m=1$: $(\sin(\pi/3)/(\pi/3))^2=(0.866/1.047)^2=0.684$. $m=2$: $(0.866/2.094)^2=0.171$. $m=3$: $\beta/2=\pi$, $\sin\pi=0$: the third order is missing ($d/a=3$). Only the ratio $a/d$ appears, so the answers do not depend on $\lambda$.""",
        r"""Tại cực đại giao thoa $d\sin\theta=m\lambda$, nên $\cos^2(\phi/2)=1$ và $\beta/2=\pi a\sin\theta/\lambda=\pi m\,a/d=m\pi/3$. $m=1$: $(\sin(\pi/3)/(\pi/3))^2=(0{,}866/1{,}047)^2=0{,}684$. $m=2$: $(0{,}866/2{,}094)^2=0{,}171$. $m=3$: $\beta/2=\pi$, $\sin\pi=0$: bậc ba bị khuyết ($d/a=3$). Chỉ có tỉ số $a/d$ xuất hiện, nên kết quả không phụ thuộc $\lambda$.""",
        chk=["rel((sin(pi/3)/(pi/3))**2, 0.684, 2e-3)", "rel((sin(2*pi/3)/(2*pi/3))**2, 0.171, 2e-3)", "close(sin(pi), 0)"]),
      E(r"""With $d/a=4$ the central diffraction maximum contains 7 interference fringes. (a) What ratio $d/a$ gives exactly 5 fringes? (b) In that case, how many fringes lie inside the first side diffraction maximum on one side (between the first and second zeros of the envelope)? (cf. Young and Freedman ch. 36, problem 19)""",
        r"""Với $d/a=4$ cực đại nhiễu xạ trung tâm chứa 7 vân giao thoa. (a) Tỉ số $d/a$ bằng bao nhiêu để có đúng 5 vân? (b) Khi đó, có bao nhiêu vân nằm trong cực đại nhiễu xạ phụ thứ nhất ở một bên (giữa điểm bằng không thứ nhất và thứ hai của đường bao)? (tham khảo Young và Freedman chương 36, bài 19)""",
        (r"""(a) $d/a=3$; (b) 2 fringes""", r"""(a) $d/a=3$; (b) 2 vân"""),
        r"""(a) Inside the central envelope the orders with $|m|<d/a$ survive: $2(d/a)-1$ fringes. $2(d/a)-1=5$ gives $d/a=3$. (b) The first side envelope runs from $a\sin\theta=\lambda$ to $2\lambda$, i.e. from interference order $m=3$ to $m=6$; both $m=3$ and $m=6$ are missing, so $m=4$ and $m=5$ remain: 2 fringes.""",
        r"""(a) Trong đường bao trung tâm, các bậc có $|m|<d/a$ còn lại: $2(d/a)-1$ vân. $2(d/a)-1=5$ cho $d/a=3$. (b) Cực đại phụ thứ nhất của đường bao trải từ $a\sin\theta=\lambda$ tới $2\lambda$, tức từ bậc giao thoa $m=3$ tới $m=6$; cả $m=3$ và $m=6$ đều bị khuyết, nên còn $m=4$ và $m=5$: 2 vân.""",
        chk="2*3 - 1 == 5 and len([q for q in range(4, 7) if q % 3 != 0]) == 2")]),

S(14, ("Several slits: maxima and zeros", "Nhiều khe: cực đại và điểm bằng không"),
  r"""Now $N$ equally spaced narrow slits (figure: eight slits and a lens that brings the parallel rays at angle $\theta$ to the point $P$). Adjacent slits have path difference $d\sin\theta$ and phase difference $\phi=2\pi d\sin\theta/\lambda$. All $N$ phasors line up when $\phi$ is a whole multiple of $2\pi$: principal maxima at
$$d\sin\theta=m\lambda,\qquad m=0,\pm1,\pm2,\dots$$
(the slide writes $\phi=2\pi$; read $\phi=2\pi m$), the same positions as for two slits. Zero intensity needs the $N$ phasors to form a **closed** polygon: for $N=8$, $\phi=\pi/4$ closes an octagon, $\phi=\pi/2$ goes twice round a square, and $\phi=\pi$ makes the phasors cancel in pairs.

Note: the bullet "minima at $\phi=\pi,3\pi,5\pi,\dots$" is the two-slit rule. For $N$ slits the zeros are at $\phi=2\pi k/N$ for every integer $k$ that is not a multiple of $N$, exactly as the phasor pictures on this slide show.""",
  r"""Bây giờ xét $N$ khe hẹp cách đều (hình: tám khe và một thấu kính đưa các tia song song nghiêng góc $\theta$ tới điểm $P$). Hai khe kề nhau có hiệu đường đi $d\sin\theta$ và hiệu pha $\phi=2\pi d\sin\theta/\lambda$. Cả $N$ vectơ pha thẳng hàng khi $\phi$ là bội nguyên của $2\pi$: cực đại chính tại
$$d\sin\theta=m\lambda,\qquad m=0,\pm1,\pm2,\dots$$
(slide viết $\phi=2\pi$; cần đọc là $\phi=2\pi m$), cùng vị trí như với hai khe. Cường độ bằng không đòi hỏi $N$ vectơ pha tạo thành một đa giác **khép kín**: với $N=8$, $\phi=\pi/4$ khép thành hình bát giác, $\phi=\pi/2$ đi hai vòng quanh một hình vuông, và $\phi=\pi$ làm các vectơ pha triệt tiêu từng đôi.

Lưu ý: dòng "cực tiểu tại $\phi=\pi,3\pi,5\pi,\dots$" là quy tắc của hai khe. Với $N$ khe, các điểm bằng không ở $\phi=2\pi k/N$ với mọi số nguyên $k$ không chia hết cho $N$, đúng như các giản đồ vectơ pha trên slide này cho thấy.""", 3,
  why=(r"""The closed-polygon picture explains the zeros, the narrow peaks of gratings and the resolving power $R=Nm$ (slide 20).""",
       r"""Hình ảnh đa giác khép kín giải thích các điểm bằng không, các đỉnh hẹp của cách tử và năng suất phân giải $R=Nm$ (slide 20)."""),
  ex=[E(r"""Six identical narrow slits. (a) How many zeros and how many secondary maxima lie between two adjacent principal maxima? (b) At which phase differences $\phi$ between $0$ and $2\pi$ are the zeros? (c) Is $\phi=\pi$ a zero?""",
        r"""Sáu khe hẹp giống nhau. (a) Giữa hai cực đại chính kề nhau có bao nhiêu điểm bằng không và bao nhiêu cực đại phụ? (b) Các điểm bằng không ứng với hiệu pha $\phi$ nào trong khoảng từ $0$ tới $2\pi$? (c) $\phi=\pi$ có phải là điểm bằng không không?""",
        (r"""(a) 5 zeros, 4 secondary maxima; (b) $\phi=\pi/3,\,2\pi/3,\,\pi,\,4\pi/3,\,5\pi/3$; (c) yes""", r"""(a) 5 điểm bằng không, 4 cực đại phụ; (b) $\phi=\pi/3,\,2\pi/3,\,\pi,\,4\pi/3,\,5\pi/3$; (c) có"""),
        r"""(a) $N-1=5$ zeros and $N-2=4$ secondary maxima. (b) $\phi=2\pi k/6=k\pi/3$, $k=1,\dots,5$: the six phasors then close a hexagon ($k=1$), go twice round a triangle ($k=2$), and so on. (c) $k=3$ gives $\phi=\pi$: the six phasors cancel in pairs, so yes (true for any even $N$, not for odd $N$).""",
        r"""(a) $N-1=5$ điểm bằng không và $N-2=4$ cực đại phụ. (b) $\phi=2\pi k/6=k\pi/3$, $k=1,\dots,5$: khi đó sáu vectơ pha khép thành hình lục giác ($k=1$), đi hai vòng quanh một tam giác ($k=2$), và cứ thế. (c) $k=3$ cho $\phi=\pi$: sáu vectơ pha triệt tiêu từng đôi, nên đúng là điểm bằng không (đúng với mọi $N$ chẵn, không đúng với $N$ lẻ).""",
        chk=["6 - 1 == 5 and 6 - 2 == 4",
             "close(Abs(sum(exp(I*q*pi/3) for q in range(6))), 0, 1e-9)",
             "close(Abs(sum(exp(I*q*pi) for q in range(6))), 0, 1e-9)"])]),

S(15, ("Several slits: principal maxima get taller and narrower", "Nhiều khe: cực đại chính cao hơn và hẹp hơn"),
  r"""The graphs compare $N=16$, $8$ and $2$ slits with the same spacing $d$. Three facts:

- the **principal maxima** stay at $d\sin\theta=m\lambda$;
- they get taller: the amplitude is $N$ times that of one slit, so the peak intensity is $N^2I_0$ ($4I_0$, $64I_0$, $256I_0$ on the graphs, with $I_0$ the intensity from one slit);
- they get narrower: the first zero beside a principal maximum is at $\phi=2\pi m\pm2\pi/N$, so the width shrinks like $1/N$.

Between two principal maxima there are $N-1$ zeros and $N-2$ small **secondary maxima** (for $N=8$: seven zeros and six small bumps). Energy check: $N$ slits pass $N$ times the power; peaks $N^2$ times higher and $1/N$ as wide carry exactly that.""",
  r"""Các đồ thị so sánh $N=16$, $8$ và $2$ khe có cùng khoảng cách $d$. Ba điều cần nhớ:

- các **cực đại chính** vẫn ở $d\sin\theta=m\lambda$;
- chúng cao hơn: biên độ gấp $N$ lần biên độ của một khe, nên cường độ đỉnh là $N^2I_0$ ($4I_0$, $64I_0$, $256I_0$ trên các đồ thị, với $I_0$ là cường độ do một khe);
- chúng hẹp hơn: điểm bằng không đầu tiên cạnh một cực đại chính ở $\phi=2\pi m\pm2\pi/N$, nên độ rộng giảm theo $1/N$.

Giữa hai cực đại chính có $N-1$ điểm bằng không và $N-2$ **cực đại phụ** nhỏ (với $N=8$: bảy điểm bằng không và sáu đỉnh nhỏ). Kiểm tra năng lượng: $N$ khe cho qua công suất gấp $N$ lần; các đỉnh cao gấp $N^2$ lần và hẹp đi $N$ lần mang đúng lượng đó.""", 3,
  why=(r"""Tall, very narrow peaks are the reason a grating with thousands of slits separates wavelengths so well.""",
       r"""Các đỉnh cao và rất hẹp là lý do một cách tử có hàng nghìn khe tách các bước sóng tốt đến vậy."""),
  ex=[E(r"""Five narrow slits with spacing $d=2.00\ \mu\text{m}$ are lit by $\lambda=500$ nm at normal incidence. Find (a) the angle of the first-order principal maximum, (b) the angle of the first zero next to the central maximum, (c) the peak intensity of the principal maxima in terms of the intensity $I_0$ from one slit.""",
        r"""Năm khe hẹp có khoảng cách $d=2{,}00\ \mu\text{m}$ được chiếu vuông góc bằng ánh sáng $\lambda=500$ nm. Tìm (a) góc của cực đại chính bậc một, (b) góc của điểm bằng không đầu tiên cạnh cực đại trung tâm, (c) cường độ đỉnh của các cực đại chính theo cường độ $I_0$ do một khe.""",
        r"""(a) $14.5^\circ$; (b) $2.87^\circ$; (c) $25I_0$""",
        r"""(a) $\sin\theta=\lambda/d=0.500/2.00=0.250$, $\theta=14.5^\circ$. (b) The first zero is at $\phi=2\pi/N$, i.e. $d\sin\theta=\lambda/N$: $\sin\theta=0.500/(5\times2.00)=0.0500$, $\theta=2.87^\circ$. (c) $N^2I_0=25I_0$.""",
        r"""(a) $\sin\theta=\lambda/d=0{,}500/2{,}00=0{,}250$, $\theta=14{,}5^\circ$. (b) Điểm bằng không đầu tiên ở $\phi=2\pi/N$, tức $d\sin\theta=\lambda/N$: $\sin\theta=0{,}500/(5\times2{,}00)=0{,}0500$, $\theta=2{,}87^\circ$. (c) $N^2I_0=25I_0$.""",
        chk=["rel(asin(0.25)*180/pi, 14.5, 2e-3)", "rel(asin(500e-9/(5*2e-6))*180/pi, 2.87, 2e-3)", "5**2 == 25"])]),

S(16, ("The diffraction grating", "Cách tử nhiễu xạ"),
  r"""A **diffraction grating** is a very large number $N$ of equal parallel slits (also called rulings or lines) of width $a$ and equal spacing $d$, the **grating spacing**. It is made by ruling grooves with a diamond point on glass or metal, or by photographic reduction of a striped pattern. Figure: cross-section $GG'$ of a transmission grating with plane waves coming from the left. The maxima are those of $N$ slits:
$$d\sin\theta=m\lambda,\qquad m=0,\pm1,\pm2,\dots$$
$m=\pm1$ are the first-order lines, $m=\pm2$ the second-order lines. Each wavelength has its own angle, so white light is spread into spectra; $m=0$ is white because all colours go straight through. Exam routine: $d=1/(\text{lines per unit length})$ in metres (600 lines/mm gives $d=1.67\ \mu\text{m}$), then $\sin\theta=m\lambda/d$, which must be $\le1$; the highest order is the largest $m$ with $m\lambda<d$.""",
  r"""**Cách tử nhiễu xạ** là một số rất lớn $N$ khe song song giống nhau (còn gọi là vạch) có độ rộng $a$ và cách đều nhau một khoảng $d$, gọi là **chu kỳ cách tử**. Cách tử được chế tạo bằng cách dùng mũi kim cương vạch các rãnh trên thủy tinh hoặc kim loại, hoặc bằng cách thu nhỏ ảnh chụp một mẫu sọc. Hình: mặt cắt $GG'$ của một cách tử truyền qua, sóng phẳng tới từ bên trái. Các cực đại chính là cực đại của $N$ khe:
$$d\sin\theta=m\lambda,\qquad m=0,\pm1,\pm2,\dots$$
$m=\pm1$ là các vạch bậc một, $m=\pm2$ là các vạch bậc hai. Mỗi bước sóng có một góc riêng, nên ánh sáng trắng bị trải thành quang phổ; bậc $m=0$ có màu trắng vì mọi màu đều đi thẳng. Quy trình làm bài: $d=1/(\text{số vạch trên một đơn vị dài})$ tính bằng mét (600 vạch/mm cho $d=1{,}67\ \mu\text{m}$), rồi $\sin\theta=m\lambda/d$, phải $\le1$; bậc cao nhất là giá trị $m$ lớn nhất thỏa $m\lambda<d$.""", 3,
  why=(r"""The grating equation is the most used formula of the chapter: spectra, wavelength measurement, highest visible order.""",
       r"""Phương trình cách tử là công thức dùng nhiều nhất của chương: quang phổ, đo bước sóng, bậc cao nhất quan sát được."""),
  ex=[E(r"""A transmission grating has $4000$ slits/cm. Light at normal incidence is deviated by $12.0^\circ$ in first order. Find (a) the wavelength, (b) the second-order angle, (c) the highest order that can be seen. (cf. Young and Freedman ch. 36, problem 31, numbers changed)""",
        r"""Một cách tử truyền qua có $4000$ khe/cm. Ánh sáng chiếu vuông góc bị lệch $12{,}0^\circ$ ở bậc một. Tìm (a) bước sóng, (b) góc ở bậc hai, (c) bậc cao nhất có thể quan sát. (tham khảo Young và Freedman chương 36, bài 31, đã đổi số liệu)""",
        r"""(a) $520$ nm; (b) $24.6^\circ$; (c) $m=4$""",
        r"""(a) $d=1/4000$ cm $=2.50\times10^{-6}$ m; $\lambda=d\sin\theta=2.50\times10^{-6}\times\sin12.0^\circ=5.20\times10^{-7}$ m. (b) $\sin\theta_2=2\lambda/d=2\sin12.0^\circ=0.416$, $\theta_2=24.6^\circ$ (not exactly $2\times12.0^\circ$: it is the sine that doubles). (c) $d/\lambda=4.81$, so $m_{max}=4$.""",
        r"""(a) $d=1/4000$ cm $=2{,}50\times10^{-6}$ m; $\lambda=d\sin\theta=2{,}50\times10^{-6}\times\sin12{,}0^\circ=5{,}20\times10^{-7}$ m. (b) $\sin\theta_2=2\lambda/d=2\sin12{,}0^\circ=0{,}416$, $\theta_2=24{,}6^\circ$ (không đúng bằng $2\times12{,}0^\circ$: chính sin mới tăng gấp đôi). (c) $d/\lambda=4{,}81$, nên $m_{max}=4$.""",
        chk=["rel(2.5e-6*sin(12*pi/180), 520e-9, 2e-3)", "rel(asin(2*sin(12*pi/180))*180/pi, 24.6, 2e-3)",
             "floor(2.5e-6/(2.5e-6*sin(12*pi/180))) == 4"])]),

S(17, ("Exp. 4.4: width of a grating spectrum", "Ví dụ 4.4: bề rộng của phổ cách tử"),
  r"""Step 1: $d=10^{-3}/600=1.67\times10^{-6}$ m. Step 2: $\theta=\arcsin(m\lambda/d)$.

- (a) First order: violet $\arcsin(380/1667)=13.2^\circ$, red $\arcsin(750/1667)=26.7^\circ$; the first-order spectrum spans $13.2^\circ$ to $26.7^\circ$.
- (b) Second order: violet $27.1^\circ$, red $63.9^\circ$ ($64.2^\circ$ with the unrounded $d=1.667\ \mu\text{m}$). Third order: violet $43.0^\circ$ ($43.2^\circ$ unrounded); red: $3\times750/1667=1.35>1$, no solution, so the third order is cut off at $\lambda=d/3=556$ nm.

The slide stops at the angles; the conclusions are: the first and second orders do **not** overlap ($26.7^\circ<27.1^\circ$), while the second and third orders **do** overlap (the third order starts at $43^\circ$, before the second ends at $64^\circ$). Neither conclusion depends on $d$: compare the products $m\lambda$; $1\times750$ nm $<2\times380=760$ nm (no overlap), but $3\times380=1140$ nm $<2\times750=1500$ nm (overlap).""",
  r"""Bước 1: $d=10^{-3}/600=1{,}67\times10^{-6}$ m. Bước 2: $\theta=\arcsin(m\lambda/d)$.

- (a) Bậc một: tím $\arcsin(380/1667)=13{,}2^\circ$, đỏ $\arcsin(750/1667)=26{,}7^\circ$; phổ bậc một trải từ $13{,}2^\circ$ tới $26{,}7^\circ$.
- (b) Bậc hai: tím $27{,}1^\circ$, đỏ $63{,}9^\circ$ ($64{,}2^\circ$ nếu dùng $d=1{,}667\ \mu\text{m}$ chưa làm tròn). Bậc ba: tím $43{,}0^\circ$ ($43{,}2^\circ$ chưa làm tròn); đỏ: $3\times750/1667=1{,}35>1$, vô nghiệm, nên phổ bậc ba bị cắt tại $\lambda=d/3=556$ nm.

Slide dừng ở các góc; kết luận là: phổ bậc một và bậc hai **không** chồng lên nhau ($26{,}7^\circ<27{,}1^\circ$), còn phổ bậc hai và bậc ba **có** chồng lên nhau (bậc ba bắt đầu ở $43^\circ$, trước khi bậc hai kết thúc ở $64^\circ$). Cả hai kết luận không phụ thuộc $d$: so sánh các tích $m\lambda$; $1\times750$ nm $<2\times380=760$ nm (không chồng), nhưng $3\times380=1140$ nm $<2\times750=1500$ nm (chồng).""", 3,
  why=(r"""Overlapping orders and impossible orders ($\sin\theta>1$) are typical exam traps; comparing $m\lambda$ values settles them without a calculator.""",
       r"""Các bậc chồng nhau và các bậc không tồn tại ($\sin\theta>1$) là bẫy điển hình trong đề thi; so sánh các giá trị $m\lambda$ giải quyết chúng mà không cần máy tính."""),
  ex=[E(r"""A grating has $500$ lines/mm; visible light ($380$–$750$ nm) falls on it normally. (a) Find the angle of the red end of the second order and of the violet end of the third order. Do these orders overlap? (b) Which third-order wavelength falls at the same angle as $700$ nm in second order?""",
        r"""Một cách tử có $500$ vạch/mm; ánh sáng khả kiến ($380$–$750$ nm) chiếu vuông góc. (a) Tìm góc của đầu đỏ phổ bậc hai và đầu tím phổ bậc ba. Hai bậc này có chồng lên nhau không? (b) Bước sóng nào ở bậc ba nằm cùng góc với bước sóng $700$ nm ở bậc hai?""",
        (r"""(a) $48.6^\circ$ and $34.8^\circ$: yes, they overlap; (b) $467$ nm""", r"""(a) $48{,}6^\circ$ và $34{,}8^\circ$: có, hai bậc chồng lên nhau; (b) $467$ nm"""),
        r"""(a) $d=2.00\times10^{-6}$ m. Red, second order: $\sin\theta=2(750\times10^{-9})/d=0.750$, $\theta=48.6^\circ$. Violet, third order: $\sin\theta=3(380\times10^{-9})/d=0.570$, $\theta=34.8^\circ$. The third order starts before the second ends: they overlap. (b) Same angle means same $m\lambda$: $3\lambda=2\times700$ nm, so $\lambda=467$ nm.""",
        r"""(a) $d=2{,}00\times10^{-6}$ m. Đỏ, bậc hai: $\sin\theta=2(750\times10^{-9})/d=0{,}750$, $\theta=48{,}6^\circ$. Tím, bậc ba: $\sin\theta=3(380\times10^{-9})/d=0{,}570$, $\theta=34{,}8^\circ$. Bậc ba bắt đầu trước khi bậc hai kết thúc: hai bậc chồng lên nhau. (b) Cùng góc nghĩa là cùng $m\lambda$: $3\lambda=2\times700$ nm, nên $\lambda=467$ nm.""",
        chk=["rel(asin(2*750e-9/2e-6)*180/pi, 48.6, 2e-3)", "rel(asin(3*380e-9/2e-6)*180/pi, 34.8, 2e-3)",
             "rel(Rational(2*700, 3), 467, 2e-3)"])]),

S(18, ("Grating spectrographs", "Máy quang phổ cách tử"),
  r"""Gratings are the standard tool to measure the spectrum of a source (**spectroscopy**). Light falls on a grating of known spacing $d$ and is spread into a spectrum; one measures the angle of each maximum and gets
$$\lambda=\frac{d\sin\theta}{m}.$$
Application in astronomy: the spectrum of sunlight (bottom-right photo) shows dark **absorption lines**, because atoms and ions in the Sun's atmosphere absorb certain wavelengths. Laboratory measurements show that each kind of atom or ion absorbs its own set of wavelengths, so comparing the dark lines with laboratory values tells us which elements are in the Sun's atmosphere (helium was first discovered this way, in the solar spectrum). The same method gives the composition of distant stars.""",
  r"""Cách tử là dụng cụ tiêu chuẩn để đo quang phổ của một nguồn sáng (**quang phổ học**). Ánh sáng chiếu vào một cách tử có chu kỳ $d$ đã biết và bị trải thành quang phổ; ta đo góc của từng cực đại và suy ra
$$\lambda=\frac{d\sin\theta}{m}.$$
Ứng dụng trong thiên văn: quang phổ ánh sáng Mặt Trời (ảnh dưới bên phải) có các **vạch hấp thụ** tối, vì các nguyên tử và ion trong khí quyển Mặt Trời hấp thụ một số bước sóng nhất định. Thí nghiệm trong phòng thí nghiệm cho thấy mỗi loại nguyên tử hay ion hấp thụ một tập bước sóng riêng, nên so sánh các vạch tối với giá trị đo trong phòng thí nghiệm cho biết khí quyển Mặt Trời chứa những nguyên tố nào (heli được phát hiện lần đầu theo cách này, trong quang phổ Mặt Trời). Cùng phương pháp đó cho biết thành phần của các ngôi sao ở xa.""", 2,
  ex=[E(r"""A grating with $600$ lines/mm shows a bright yellow line at $20.7^\circ$ in first order. Find its wavelength. Which element could it be?""",
        r"""Một cách tử $600$ vạch/mm cho một vạch vàng sáng ở góc $20{,}7^\circ$ trong bậc một. Tìm bước sóng của vạch. Đó có thể là nguyên tố nào?""",
        (r"""$\lambda=589$ nm (sodium)""", r"""$\lambda=589$ nm (natri)"""),
        r"""$d=1.667\times10^{-6}$ m; $\lambda=d\sin\theta/m=1.667\times10^{-6}\times0.3535/1=5.89\times10^{-7}$ m $=589$ nm, the yellow sodium line.""",
        r"""$d=1{,}667\times10^{-6}$ m; $\lambda=d\sin\theta/m=1{,}667\times10^{-6}\times0{,}3535/1=5{,}89\times10^{-7}$ m $=589$ nm, vạch vàng của natri.""",
        chk="rel(1e-3/600*sin(20.7*pi/180), 589e-9, 2e-3)")]),

S(19, ("Resolution of a grating spectrograph", "Năng suất phân giải của máy quang phổ cách tử"),
  r"""How close can two wavelengths be and still be seen as two lines? The **chromatic resolving power** is
$$R=\frac{\lambda}{\Delta\lambda},$$
where $\Delta\lambda$ is the smallest wavelength difference the spectrograph can distinguish near $\lambda$. (The slide's wording calls $R$ itself "the minimum wavelength difference"; strictly $R$ is the ratio, and a large $R$ means a good instrument.) The figure is a grating spectrograph used in astronomy: light from the telescope arrives by optical fibre (1), a concave mirror makes it parallel (2), it passes through the grating (3), lenses and a second concave mirror focus it (4, 5) onto an electronic detector (6). To find $R$ we need three facts: the $m$th principal maximum has $\phi=2\pi m$; the first zero beside it has $\phi=2\pi m+2\pi/N$; and $\phi=2\pi d\sin\theta/\lambda$.""",
  r"""Hai bước sóng có thể gần nhau đến mức nào mà vẫn thấy được thành hai vạch? **Năng suất phân giải sắc** là
$$R=\frac{\lambda}{\Delta\lambda},$$
trong đó $\Delta\lambda$ là hiệu bước sóng nhỏ nhất mà máy quang phổ còn phân biệt được ở gần $\lambda$. (Câu chữ trên slide gọi chính $R$ là "hiệu bước sóng nhỏ nhất"; nói chặt chẽ thì $R$ là tỉ số, và $R$ lớn nghĩa là máy tốt.) Hình vẽ là một máy quang phổ cách tử dùng trong thiên văn: ánh sáng từ kính thiên văn đến qua cáp quang (1), một gương lõm biến nó thành chùm song song (2), chùm đi qua cách tử (3), các thấu kính và một gương lõm thứ hai hội tụ nó (4, 5) lên một đầu thu điện tử (6). Để tìm $R$ ta cần ba điều: cực đại chính bậc $m$ có $\phi=2\pi m$; điểm bằng không đầu tiên cạnh nó có $\phi=2\pi m+2\pi/N$; và $\phi=2\pi d\sin\theta/\lambda$.""", 2,
  ex=[E(r"""The yellow sodium doublet has $\lambda=589.00$ nm and $589.59$ nm. What resolving power is needed to separate them, and how many slits must be illuminated in first order?""",
        r"""Vạch kép màu vàng của natri có $\lambda=589{,}00$ nm và $589{,}59$ nm. Cần năng suất phân giải bao nhiêu để tách chúng, và phải chiếu sáng bao nhiêu khe nếu dùng bậc một?""",
        (r"""$R\approx999$, so about $1000$ slits""", r"""$R\approx999$, nên cần khoảng $1000$ khe"""),
        r"""$\Delta\lambda=0.59$ nm and $\lambda\approx589.3$ nm, so $R=589.3/0.59=999$. In first order $R=Nm=N$, so about $N=1000$ slits must be illuminated (a 1 mm wide patch of a 1000 lines/mm grating would just do it).""",
        r"""$\Delta\lambda=0{,}59$ nm và $\lambda\approx589{,}3$ nm, nên $R=589{,}3/0{,}59=999$. Ở bậc một $R=Nm=N$, nên cần chiếu sáng khoảng $N=1000$ khe (một vùng rộng 1 mm của cách tử 1000 vạch/mm là vừa đủ).""",
        chk="rel(589.3/0.59, 999, 2e-3)")]),

S(20, ("Resolving power of a grating: $R=Nm$", "Năng suất phân giải của cách tử: $R=Nm$"),
  r"""Derivation. Differentiate $\phi=2\pi d\sin\theta/\lambda$: $\mathrm{d}\phi=\dfrac{2\pi d\cos\theta\,\mathrm{d}\theta}{\lambda}$ (careful: on the slide the letter d is both the grating spacing in $d\cos\theta$ and the differential in $\mathrm{d}\theta$). From a maximum to its first zero $\mathrm{d}\phi=2\pi/N$, so the half-width of a principal maximum is given by $d\cos\theta\,\mathrm{d}\theta=\lambda/N$. Two wavelengths $\lambda$ and $\lambda+\Delta\lambda$ have maxima separated by $d\cos\theta\,\mathrm{d}\theta=m\,\mathrm{d}\lambda$ (differentiate $d\sin\theta=m\lambda$). They are just resolved when the maximum of one falls on the first zero of the other (Rayleigh's idea again), so $\lambda/N=m\,\Delta\lambda$:
$$R=\frac{\lambda}{\Delta\lambda}=Nm .$$
$R$ grows with the **total number of illuminated slits** $N$ and with the order $m$; it does not depend on $d$ directly.""",
  r"""Chứng minh. Lấy vi phân $\phi=2\pi d\sin\theta/\lambda$: $\mathrm{d}\phi=\dfrac{2\pi d\cos\theta\,\mathrm{d}\theta}{\lambda}$ (cẩn thận: trên slide chữ d vừa là chu kỳ cách tử trong $d\cos\theta$ vừa là ký hiệu vi phân trong $\mathrm{d}\theta$). Từ một cực đại tới điểm bằng không đầu tiên $\mathrm{d}\phi=2\pi/N$, nên nửa độ rộng của một cực đại chính cho bởi $d\cos\theta\,\mathrm{d}\theta=\lambda/N$. Hai bước sóng $\lambda$ và $\lambda+\Delta\lambda$ có các cực đại cách nhau $d\cos\theta\,\mathrm{d}\theta=m\,\mathrm{d}\lambda$ (lấy vi phân $d\sin\theta=m\lambda$). Chúng vừa đủ phân giải khi cực đại của bước sóng này rơi vào điểm bằng không đầu tiên của bước sóng kia (lại là ý tưởng của Rayleigh), nên $\lambda/N=m\,\Delta\lambda$:
$$R=\frac{\lambda}{\Delta\lambda}=Nm .$$
$R$ tăng theo **tổng số khe được chiếu sáng** $N$ và theo bậc $m$; nó không phụ thuộc trực tiếp vào $d$.""", 3,
  why=(r"""$R=Nm$ is short to remember and often asked (minimum number of slits to resolve two lines).""",
       r"""$R=Nm$ dễ nhớ và thường được hỏi (số khe tối thiểu để phân giải hai vạch)."""),
  ex=[E(r"""A hydrogen line is at $656.45$ nm; the same line of deuterium is at $656.27$ nm. What is the minimum number of slits needed to resolve them in second order? (cf. Young and Freedman ch. 36, problem 33)""",
        r"""Một vạch của hiđrô ở $656{,}45$ nm; vạch tương ứng của đơteri ở $656{,}27$ nm. Cần tối thiểu bao nhiêu khe để phân giải chúng ở bậc hai? (tham khảo Young và Freedman chương 36, bài 33)""",
        r"""$N\ge1824$""",
        r"""$\Delta\lambda=0.18$ nm, $R=\lambda/\Delta\lambda=656.45/0.18=3.647\times10^3$. Second order: $N=R/m=3647/2=1823.5$, so at least $1824$ slits.""",
        r"""$\Delta\lambda=0{,}18$ nm, $R=\lambda/\Delta\lambda=656{,}45/0{,}18=3{,}647\times10^3$. Bậc hai: $N=R/m=3647/2=1823{,}5$, nên cần ít nhất $1824$ khe.""",
        chk="ceiling(656.45/0.18/2) == 1824")]),

S(21, ("X-ray diffraction: crystals as 3D gratings", "Nhiễu xạ tia X: tinh thể như cách tử ba chiều"),
  r"""X-rays have $\lambda\sim10^{-10}$ m $=0.1$ nm (discovered by Röntgen in 1895). An ordinary grating is useless for them, but in 1912 von Laue proposed that a crystal, with atoms spaced by a few tenths of a nanometre, is a natural **three-dimensional grating**. Figure: X-rays from a tube pass a lead screen (which makes a narrow beam) and a thin crystal; most go straight through, but some are scattered by the atoms and interfere, giving spots on the film. Bottom pictures: the NaCl lattice (chloride and sodium ions) and the Laue pattern of quartz, whose symmetric spots reflect the crystal symmetry.""",
  r"""Tia X có $\lambda\sim10^{-10}$ m $=0{,}1$ nm (Röntgen phát hiện năm 1895). Cách tử thông thường vô dụng đối với chúng, nhưng năm 1912 von Laue đề xuất rằng tinh thể, với các nguyên tử cách nhau vài phần mười nanômét, là một **cách tử ba chiều** tự nhiên. Hình: tia X từ một ống phát đi qua màn chì (để tạo chùm hẹp) và một tinh thể mỏng; phần lớn đi thẳng, nhưng một số bị các nguyên tử tán xạ và giao thoa, tạo các vết trên phim. Hình dưới: mạng tinh thể NaCl (ion clorua và ion natri) và ảnh Laue của thạch anh, với các vết đối xứng phản ánh tính đối xứng của tinh thể.""", 2),

S(22, ("A simple model: the Bragg condition", "Mô hình đơn giản: điều kiện Bragg"),
  r"""Model: a rectangular array of scatterers, spacing $a$ along a row and $d$ between rows. Within one row (middle figure) the path difference of two neighbours is $a\cos\theta_a-a\cos\theta_r$, which is zero when $\theta_r=\theta_a$: each row acts like a mirror. Between adjacent rows (right figure) the lower ray travels an extra $d\sin\theta$ on the way in and $d\sin\theta$ on the way out, in total $2d\sin\theta$ (the slide says "path length"; it is the path **difference**). All rows add in phase when
$$2d\sin\theta=m\lambda,\qquad m=1,2,3,\dots$$
the **Bragg condition**. Big warning: here $\theta$ is measured from the **planes** (glancing angle), not from the normal as in the grating formula; the beam is deviated by $2\theta$.""",
  r"""Mô hình: một mảng chữ nhật các tâm tán xạ, khoảng cách $a$ dọc theo một hàng và $d$ giữa các hàng. Trong một hàng (hình giữa), hiệu đường đi của hai tâm kề nhau là $a\cos\theta_a-a\cos\theta_r$, bằng không khi $\theta_r=\theta_a$: mỗi hàng hoạt động như một gương. Giữa hai hàng kề nhau (hình phải), tia phía dưới đi thêm $d\sin\theta$ lúc tới và $d\sin\theta$ lúc ra, tổng cộng $2d\sin\theta$ (slide viết "path length"; thực chất là **hiệu** đường đi). Mọi hàng cộng cùng pha khi
$$2d\sin\theta=m\lambda,\qquad m=1,2,3,\dots$$
đó là **điều kiện Bragg**. Cảnh báo quan trọng: ở đây $\theta$ đo từ **mặt phẳng mạng** (góc trượt), không phải từ pháp tuyến như trong công thức cách tử; chùm tia bị lệch một góc $2\theta$.""", 3,
  why=(r"""Bragg's law gives atomic spacings from measured angles; using the angle from the normal is the classic mistake.""",
       r"""Định luật Bragg cho khoảng cách nguyên tử từ các góc đo được; dùng góc so với pháp tuyến là lỗi kinh điển."""),
  ex=[E(r"""Monochromatic X-rays reflect from atomic planes spaced $0.350$ nm apart; the first-order Bragg maximum occurs when the incident and reflected rays make $25.0^\circ$ with the planes. Find the wavelength. What would a student get by wrongly using the angle from the normal? (cf. Young and Freedman ch. 36, problem 36, numbers changed)""",
        r"""Tia X đơn sắc phản xạ trên các mặt phẳng nguyên tử cách nhau $0{,}350$ nm; cực đại Bragg bậc một xảy ra khi tia tới và tia phản xạ hợp với mặt phẳng mạng góc $25{,}0^\circ$. Tìm bước sóng. Một sinh viên dùng nhầm góc so với pháp tuyến sẽ được kết quả bao nhiêu? (tham khảo Young và Freedman chương 36, bài 36, đã đổi số liệu)""",
        (r"""$\lambda=0.296$ nm (the wrong angle $65.0^\circ$ would give $0.634$ nm)""", r"""$\lambda=0{,}296$ nm (dùng nhầm góc $65{,}0^\circ$ sẽ ra $0{,}634$ nm)"""),
        r"""$m=1$: $\lambda=2d\sin\theta=2(0.350\text{ nm})\sin25.0^\circ=0.296$ nm. Using $65.0^\circ$ (the angle from the normal) would give $2(0.350)\sin65.0^\circ=0.634$ nm, which is wrong.""",
        r"""$m=1$: $\lambda=2d\sin\theta=2(0{,}350\text{ nm})\sin25{,}0^\circ=0{,}296$ nm. Dùng $65{,}0^\circ$ (góc so với pháp tuyến) sẽ cho $2(0{,}350)\sin65{,}0^\circ=0{,}634$ nm, là sai.""",
        chk=["rel(2*0.35*sin(25*pi/180), 0.296, 2e-3)", "rel(2*0.35*sin(65*pi/180), 0.634, 2e-3)"])]),

S(23, ("Crystal planes and applications of X-ray diffraction", "Mặt phẳng mạng tinh thể và ứng dụng của nhiễu xạ tia X"),
  r"""In a real crystal we can draw many families of parallel **planes** through the atoms. Waves scattered by all atoms of one plane add in phase when the angles of incidence and scattering are equal, and successive planes add in phase when $2d\sin\theta=m\lambda$, with $d$ the spacing of that family (small typo on the slide: "The is" should read "There is"). The cubic crystal in the figure has planes parallel to the faces ($d=a$), diagonal planes ($d=a/\sqrt2$) and others ($d=a/\sqrt3$): each family gives **Bragg reflections** at its own angles. Measuring all these angles reveals the structure. This is how the crystal structures of solids are found, and also the structure of liquids and of large organic molecules: the 1953 X-ray picture of DNA (right) revealed its double helix.""",
  r"""Trong một tinh thể thực, ta có thể vẽ nhiều họ **mặt phẳng** song song đi qua các nguyên tử. Sóng tán xạ từ mọi nguyên tử của một mặt phẳng cộng cùng pha khi góc tới và góc tán xạ bằng nhau, và các mặt phẳng liên tiếp cộng cùng pha khi $2d\sin\theta=m\lambda$, với $d$ là khoảng cách của họ mặt phẳng đó (lỗi gõ nhỏ trên slide: "The is" cần đọc là "There is"). Tinh thể lập phương trong hình có các mặt phẳng song song với các mặt khối ($d=a$), các mặt chéo ($d=a/\sqrt2$) và những mặt khác ($d=a/\sqrt3$): mỗi họ cho **phản xạ Bragg** ở các góc riêng. Đo tất cả các góc này sẽ tìm ra cấu trúc. Đây là cách xác định cấu trúc tinh thể của chất rắn, và cả cấu trúc của chất lỏng và các phân tử hữu cơ lớn: ảnh tia X của DNA năm 1953 (bên phải) đã cho thấy cấu trúc xoắn kép.""", 2,
  ex=[E(r"""A simple cubic crystal has $a=0.400$ nm. For X-rays of $0.154$ nm, find the first-order Bragg angle for the planes with spacing $d=a$, $a/\sqrt2$ and $a/\sqrt3$.""",
        r"""Một tinh thể lập phương đơn giản có $a=0{,}400$ nm. Với tia X bước sóng $0{,}154$ nm, tìm góc Bragg bậc một cho các họ mặt phẳng có khoảng cách $d=a$, $a/\sqrt2$ và $a/\sqrt3$.""",
        r"""$11.1^\circ$, $15.8^\circ$, $19.5^\circ$""",
        r"""$\sin\theta=\lambda/(2d)$. $d=0.400$ nm: $\sin\theta=0.1925$, $\theta=11.1^\circ$. $d=0.283$ nm: $\sin\theta=0.272$, $\theta=15.8^\circ$. $d=0.231$ nm: $\sin\theta=0.333$, $\theta=19.5^\circ$. Smaller spacing gives a larger Bragg angle.""",
        r"""$\sin\theta=\lambda/(2d)$. $d=0{,}400$ nm: $\sin\theta=0{,}1925$, $\theta=11{,}1^\circ$. $d=0{,}283$ nm: $\sin\theta=0{,}272$, $\theta=15{,}8^\circ$. $d=0{,}231$ nm: $\sin\theta=0{,}333$, $\theta=19{,}5^\circ$. Khoảng cách mặt phẳng càng nhỏ thì góc Bragg càng lớn.""",
        chk=["rel(asin(0.154/(2*0.4))*180/pi, 11.1, 2e-3)", "rel(asin(0.154/(2*0.4/sqrt(2)))*180/pi, 15.8, 2e-3)",
             "rel(asin(0.154/(2*0.4/sqrt(3)))*180/pi, 19.5, 2e-3)"])]),

S(24, ("Exp. 4.5: X-ray diffraction from silicon", "Ví dụ 4.5: nhiễu xạ tia X trên silic"),
  r"""Data: $\lambda=0.154$ nm, first strong maximum at $\theta=34.5^\circ$ from the planes. "First" maximum as the angle increases from zero means $m=1$.

(a) $$d=\frac{m\lambda}{2\sin\theta}=\frac{1\times0.154}{2\sin34.5^\circ}=\frac{0.154}{1.133}=0.136\ \text{nm}.$$

(b) Other orders: $\sin\theta=\dfrac{m\lambda}{2d}=0.566\,m$. For $m=2$, $\sin\theta=1.13>1$: impossible. In general $m\le2d/\lambda=1.77$, so only $m=1$ exists and there are no other maxima from these planes. To see higher orders one needs a shorter wavelength (exercise below).""",
  r"""Số liệu: $\lambda=0{,}154$ nm, cực đại mạnh đầu tiên ở $\theta=34{,}5^\circ$ so với mặt phẳng mạng. Cực đại "đầu tiên" khi tăng góc từ không nghĩa là $m=1$.

(a) $$d=\frac{m\lambda}{2\sin\theta}=\frac{1\times0{,}154}{2\sin34{,}5^\circ}=\frac{0{,}154}{1{,}133}=0{,}136\ \text{nm}.$$

(b) Các bậc khác: $\sin\theta=\dfrac{m\lambda}{2d}=0{,}566\,m$. Với $m=2$, $\sin\theta=1{,}13>1$: không thể. Tổng quát $m\le2d/\lambda=1{,}77$, nên chỉ có $m=1$ và không có cực đại nào khác từ họ mặt phẳng này. Muốn thấy bậc cao hơn cần bước sóng ngắn hơn (bài tập bên dưới).""", 3,
  why=(r"""Spacing from a Bragg angle and the "is there another order?" test ($\sin\theta\le1$) are both exam staples.""",
       r"""Tìm khoảng cách mặt phẳng từ góc Bragg và phép thử "có bậc nào khác không?" ($\sin\theta\le1$) đều là dạng bài quen thuộc trong đề thi."""),
  ex=[E(r"""The same silicon planes ($d=0.136$ nm) are probed with $0.0710$ nm X-rays. Find all the Bragg angles.""",
        r"""Cùng họ mặt phẳng silic đó ($d=0{,}136$ nm) được khảo sát bằng tia X bước sóng $0{,}0710$ nm. Tìm tất cả các góc Bragg.""",
        r"""$15.1^\circ$, $31.5^\circ$, $51.5^\circ$ ($m=1,2,3$)""",
        r"""$\sin\theta=m\lambda/(2d)=0.261\,m$. $m=1$: $\theta=15.1^\circ$; $m=2$: $\sin\theta=0.522$, $\theta=31.5^\circ$; $m=3$: $\sin\theta=0.783$, $\theta=51.5^\circ$; $m=4$: $\sin\theta=1.04>1$, impossible. Three orders.""",
        r"""$\sin\theta=m\lambda/(2d)=0{,}261\,m$. $m=1$: $\theta=15{,}1^\circ$; $m=2$: $\sin\theta=0{,}522$, $\theta=31{,}5^\circ$; $m=3$: $\sin\theta=0{,}783$, $\theta=51{,}5^\circ$; $m=4$: $\sin\theta=1{,}04>1$, không thể. Có ba bậc.""",
        chk=["rel(asin(0.071/(2*0.136))*180/pi, 15.1, 5e-3)", "rel(asin(2*0.071/(2*0.136))*180/pi, 31.5, 5e-3)",
             "rel(asin(3*0.071/(2*0.136))*180/pi, 51.5, 5e-3)", "4*0.071/(2*0.136) > 1"])]),

S(25, ("Circular apertures: the Airy disk", "Lỗ tròn: đĩa Airy"),
  r"""A **circular** aperture of diameter $D$ (a lens, the pupil of the eye, a telescope mirror) gives a central bright disk, the **Airy disk**, surrounded by dark and bright rings. The first dark ring, the edge of the Airy disk, is at
$$\sin\theta_1=1.22\frac{\lambda}{D},$$
further dark rings at $2.23\lambda/D$ and $3.24\lambda/D$, and bright rings at $1.63\lambda/D$, $2.68\lambda/D$, $3.70\lambda/D$. Compare with the slit ($\sin\theta_1=\lambda/a$): the factor 1.22 appears because the aperture is round. $D$ is the **diameter**, not the radius. The Airy disk carries about 84% of the light and the rings are faint (photo).""",
  r"""Một lỗ **tròn** đường kính $D$ (thấu kính, con ngươi mắt, gương kính thiên văn) cho một đĩa sáng ở giữa, gọi là **đĩa Airy**, bao quanh bởi các vòng tối và sáng. Vòng tối thứ nhất, tức mép của đĩa Airy, ở
$$\sin\theta_1=1{,}22\frac{\lambda}{D},$$
các vòng tối tiếp theo ở $2{,}23\lambda/D$ và $3{,}24\lambda/D$, các vòng sáng ở $1{,}63\lambda/D$, $2{,}68\lambda/D$, $3{,}70\lambda/D$. So với khe ($\sin\theta_1=\lambda/a$): thừa số 1,22 xuất hiện vì lỗ có dạng tròn. $D$ là **đường kính**, không phải bán kính. Đĩa Airy chứa khoảng 84% ánh sáng và các vòng rất mờ (ảnh chụp).""", 3,
  why=(r"""$1.22\lambda/D$ sets the sharpness of every optical instrument; it is used in Rayleigh's criterion on the next two slides.""",
       r"""$1{,}22\lambda/D$ quyết định độ nét của mọi dụng cụ quang học; nó được dùng trong tiêu chuẩn Rayleigh ở hai slide tiếp theo."""),
  ex=[E(r"""Light of wavelength $550$ nm passes through a pinhole of diameter $10.0\ \mu\text{m}$; the screen is $3.00$ m away. Find the diameter of the Airy disk on the screen. (cf. Young and Freedman ch. 36, problem 37, numbers changed)""",
        r"""Ánh sáng bước sóng $550$ nm đi qua một lỗ kim đường kính $10{,}0\ \mu\text{m}$; màn cách lỗ $3{,}00$ m. Tìm đường kính đĩa Airy trên màn. (tham khảo Young và Freedman chương 36, bài 37, đã đổi số liệu)""",
        (r"""about $0.40$ m ($0.404$ m)""", r"""khoảng $0{,}40$ m ($0{,}404$ m)"""),
        r"""$\sin\theta_1=1.22\times550\times10^{-9}/(10.0\times10^{-6})=0.0671$, $\theta_1=0.0672$ rad. Radius on the screen $=x\tan\theta_1=3.00\times0.0673=0.202$ m; diameter $=0.404$ m. Do not forget the factor 2 between radius and diameter.""",
        r"""$\sin\theta_1=1{,}22\times550\times10^{-9}/(10{,}0\times10^{-6})=0{,}0671$, $\theta_1=0{,}0672$ rad. Bán kính trên màn $=x\tan\theta_1=3{,}00\times0{,}0673=0{,}202$ m; đường kính $=0{,}404$ m. Đừng quên thừa số 2 giữa bán kính và đường kính.""",
        chk="rel(2*3.0*tan(asin(1.22*550e-9/10e-6)), 0.404, 2e-3)")]),

S(26, ("Rayleigh's criterion and resolving power", "Tiêu chuẩn Rayleigh và năng suất phân giải"),
  r"""Diffraction limits how fine a detail an instrument can show. **Rayleigh's criterion**: two point sources are just resolved when the centre of one Airy pattern falls on the first dark ring of the other, i.e. when their angular separation is
$$\theta_{min}\approx1.22\frac{\lambda}{D}\quad(\text{small angles}).$$
The **limit of resolution** is this smallest separation; the smaller it is, the greater the **resolving power**. The photographs: four point sources seen through a small, a medium and a large aperture; with the small aperture sources 3 and 4 merge into one blob, with the large one all four are separate. That is why big telescopes are built: a larger $D$ reduces diffraction. Radio waves have long wavelengths, so radio astronomers combine many dishes spread over tens of kilometres, like the Very Large Array in New Mexico (photo), to act as one huge aperture.""",
  r"""Nhiễu xạ giới hạn độ chi tiết mà một dụng cụ có thể cho thấy. **Tiêu chuẩn Rayleigh**: hai nguồn điểm vừa đủ phân giải khi tâm của ảnh Airy này rơi vào vòng tối thứ nhất của ảnh kia, tức là khi khoảng cách góc giữa chúng bằng
$$\theta_{min}\approx1{,}22\frac{\lambda}{D}\quad(\text{góc nhỏ}).$$
**Giới hạn phân giải** là khoảng cách nhỏ nhất này; nó càng nhỏ thì **năng suất phân giải** càng lớn. Các ảnh chụp: bốn nguồn điểm nhìn qua lỗ nhỏ, vừa và lớn; với lỗ nhỏ, nguồn 3 và 4 nhòe thành một vệt, với lỗ lớn cả bốn nguồn tách rời. Vì thế người ta chế tạo kính thiên văn lớn: $D$ lớn hơn làm giảm nhiễu xạ. Sóng vô tuyến có bước sóng dài, nên các nhà thiên văn vô tuyến ghép nhiều chảo ăng-ten trải trên hàng chục kilômét, như hệ Very Large Array ở New Mexico (ảnh), để hoạt động như một khẩu độ khổng lồ.""", 3,
  why=(r"""Rayleigh problems (satellites, the eye, telescopes, cameras) are frequent in finals: angle $=$ separation/distance in radians, then solve for $D$ or for the separation.""",
       r"""Các bài Rayleigh (vệ tinh, mắt, kính thiên văn, máy ảnh) thường gặp trong đề cuối kỳ: góc $=$ khoảng cách/tầm xa tính bằng radian, rồi giải ra $D$ hoặc khoảng cách."""),
  ex=[E(r"""Two satellites $1000$ km above you are $25$ km apart and broadcast $3.0$ cm microwaves. What minimum receiving-dish diameter resolves the two transmissions? (cf. Young and Freedman ch. 36, problem 39, numbers changed)""",
        r"""Hai vệ tinh ở độ cao $1000$ km phía trên bạn, cách nhau $25$ km, phát vi sóng bước sóng $3{,}0$ cm. Đường kính chảo thu tối thiểu là bao nhiêu để phân giải được hai nguồn phát? (tham khảo Young và Freedman chương 36, bài 39, đã đổi số liệu)""",
        r"""$D\approx1.46$ m""",
        r"""Angular separation $\theta=25/1000=0.025$ rad. Rayleigh: $\theta=1.22\lambda/D$, so $D=1.22\times0.030/0.025=1.46$ m.""",
        r"""Khoảng cách góc $\theta=25/1000=0{,}025$ rad. Rayleigh: $\theta=1{,}22\lambda/D$, nên $D=1{,}22\times0{,}030/0{,}025=1{,}46$ m.""",
        chk="rel(1.22*0.03/0.025, 1.46, 1e-2)"),
      E(r"""The Hubble Space Telescope has an aperture $D=2.4$ m. For $\lambda=550$ nm, what is the smallest crater on the Moon ($3.84\times10^8$ m away) that it can resolve? (cf. Young and Freedman ch. 36, problem 43)""",
        r"""Kính thiên văn không gian Hubble có khẩu độ $D=2{,}4$ m. Với $\lambda=550$ nm, miệng núi lửa nhỏ nhất trên Mặt Trăng (cách $3{,}84\times10^8$ m) mà nó phân giải được có kích thước bao nhiêu? (tham khảo Young và Freedman chương 36, bài 43)""",
        (r"""about $1.1\times10^2$ m""", r"""khoảng $1{,}1\times10^2$ m"""),
        r"""$\theta_{min}=1.22\times550\times10^{-9}/2.4=2.80\times10^{-7}$ rad. Size $=L\theta_{min}=3.84\times10^8\times2.80\times10^{-7}=107$ m, about 110 m.""",
        r"""$\theta_{min}=1{,}22\times550\times10^{-9}/2{,}4=2{,}80\times10^{-7}$ rad. Kích thước $=L\theta_{min}=3{,}84\times10^8\times2{,}80\times10^{-7}=107$ m, khoảng 110 m.""",
        chk=["rel(1.22*550e-9/2.4, 2.80e-7, 2e-3)", "rel(3.84e8*1.22*550e-9/2.4, 107, 5e-3)"])]),

S(27, ("Exp. 4.6: resolving power of a camera lens", "Ví dụ 4.6: năng suất phân giải của ống kính máy ảnh"),
  r"""(a) Aperture: $D=f/(f\text{-number})=50/2=25$ mm. Rayleigh angle:
$$\theta\approx1.22\frac{\lambda}{D}=1.22\frac{500\times10^{-9}}{25\times10^{-3}}=2.44\times10^{-5}\ \text{rad}.$$
The object is at $s=9.0$ m $\gg f$, so the image is practically in the focal plane, $s'\approx f=50$ mm (exactly $50.3$ mm from $1/s+1/s'=1/f$). Object and image subtend the same angle at the lens: $y=s\theta=9.0\times2.44\times10^{-5}=2.2\times10^{-4}$ m $=0.22$ mm, and $y'=s'\theta=50\times10^{-3}\times2.44\times10^{-5}=1.2\times10^{-6}$ m $=1.2\ \mu\text{m}$. Note: in these two lines the slide writes $2.5\times10^{-5}$; the angle is $2.4\times10^{-5}$ rad, and the printed results $2.2\times10^{-4}$ and $1.2\times10^{-6}$ are the ones that go with $2.44\times10^{-5}$.

(b) At $f/16$ the diameter is $50/16=3.1$ mm, 8 times smaller, so $\theta$, $y$ and $y'$ are 8 times larger: $y=1.8$ mm and $y'=9.8\ \mu\text{m}$ (the slide's $9.6\ \mu\text{m}$ comes from multiplying the rounded $1.2\ \mu\text{m}$). Stopping down gives more depth of field but a worse diffraction-limited resolution.""",
  r"""(a) Khẩu độ: $D=f/(\text{số }f)=50/2=25$ mm. Góc Rayleigh:
$$\theta\approx1{,}22\frac{\lambda}{D}=1{,}22\frac{500\times10^{-9}}{25\times10^{-3}}=2{,}44\times10^{-5}\ \text{rad}.$$
Vật ở $s=9{,}0$ m $\gg f$, nên ảnh gần như nằm trên mặt phẳng tiêu, $s'\approx f=50$ mm (chính xác là $50{,}3$ mm theo $1/s+1/s'=1/f$). Từ quang tâm thấu kính, vật và ảnh được nhìn dưới cùng một góc: $y=s\theta=9{,}0\times2{,}44\times10^{-5}=2{,}2\times10^{-4}$ m $=0{,}22$ mm, và $y'=s'\theta=50\times10^{-3}\times2{,}44\times10^{-5}=1{,}2\times10^{-6}$ m $=1{,}2\ \mu\text{m}$. Lưu ý: ở hai dòng này slide viết $2{,}5\times10^{-5}$; góc đúng là $2{,}4\times10^{-5}$ rad, và các kết quả in ra $2{,}2\times10^{-4}$ và $1{,}2\times10^{-6}$ là kết quả đi với $2{,}44\times10^{-5}$.

(b) Ở $f/16$ đường kính là $50/16=3{,}1$ mm, nhỏ hơn 8 lần, nên $\theta$, $y$ và $y'$ lớn hơn 8 lần: $y=1{,}8$ mm và $y'=9{,}8\ \mu\text{m}$ (con số $9{,}6\ \mu\text{m}$ trên slide là do nhân với giá trị đã làm tròn $1{,}2\ \mu\text{m}$). Khép khẩu độ làm tăng độ sâu trường ảnh nhưng làm giảm năng suất phân giải giới hạn bởi nhiễu xạ.""", 3,
  why=(r"""A full exam-type chain: $f$-number to $D$, Rayleigh angle, then lens geometry; the same steps answer camera, eye and telescope questions.""",
       r"""Một chuỗi bước đúng kiểu đề thi: từ số $f$ ra $D$, góc Rayleigh, rồi hình học thấu kính; cùng các bước này trả lời các câu hỏi về máy ảnh, mắt và kính thiên văn."""),
  ex=[E(r"""A telephoto lens has $f=200$ mm and maximum aperture $f/4.0$; it photographs a bird $20$ m away ($\lambda=550$ nm). Find the smallest feature on the bird that the lens can resolve (a) at $f/4.0$, (b) stopped down to $f/22$. (cf. Young and Freedman ch. 36, problem 42, numbers changed)""",
        r"""Một ống kính tele có $f=200$ mm và khẩu độ lớn nhất $f/4{,}0$; nó chụp một con chim cách $20$ m ($\lambda=550$ nm). Tìm chi tiết nhỏ nhất trên con chim mà ống kính phân giải được (a) ở $f/4{,}0$, (b) khi khép xuống $f/22$. (tham khảo Young và Freedman chương 36, bài 42, đã đổi số liệu)""",
        r"""(a) $0.27$ mm; (b) $1.5$ mm""",
        r"""(a) $D=200/4.0=50$ mm; $\theta=1.22\times550\times10^{-9}/0.050=1.34\times10^{-5}$ rad; $y=s\theta=20\times1.34\times10^{-5}=2.7\times10^{-4}$ m. (b) $D=200/22=9.09$ mm; $\theta=7.38\times10^{-5}$ rad; $y=1.48\times10^{-3}$ m, about 5.5 times worse (the ratio $22/4$).""",
        r"""(a) $D=200/4{,}0=50$ mm; $\theta=1{,}22\times550\times10^{-9}/0{,}050=1{,}34\times10^{-5}$ rad; $y=s\theta=20\times1{,}34\times10^{-5}=2{,}7\times10^{-4}$ m. (b) $D=200/22=9{,}09$ mm; $\theta=7{,}38\times10^{-5}$ rad; $y=1{,}48\times10^{-3}$ m, kém hơn khoảng 5,5 lần (tỉ số $22/4$).""",
        chk=["rel(20*1.22*550e-9/(0.2/4), 2.7e-4, 1e-2)", "rel(20*1.22*550e-9/(0.2/22), 1.48e-3, 5e-3)"])]),

S(28, ("Holography: recording and viewing", "Kỹ thuật toàn ký: ghi và tái tạo ảnh"),
  r"""**Holography** records and reproduces a three-dimensional image by interference. Recording (left figure): a beam splitter divides a laser beam; the **reference beam** goes (via mirrors) straight to the film, the **object beam** lights the object, and the light scattered by the object meets the reference beam on the film. The developed film, the **hologram**, is the record of this interference pattern; because the two beams are coherent it stores both the amplitude and the phase of the object wave. Viewing (right figure): a reconstruction beam shines through the transparent film, the recorded pattern diffracts it, and the observer sees a **virtual image** behind the hologram, where the object was, plus a **real image** on the other side.""",
  r"""**Kỹ thuật toàn ký** (holography) ghi lại và tái tạo ảnh ba chiều nhờ giao thoa. Ghi ảnh (hình trái): bộ tách chùm chia chùm laser làm hai; **chùm tham chiếu** đi (qua các gương) thẳng tới phim, **chùm vật** chiếu sáng vật, và ánh sáng do vật tán xạ gặp chùm tham chiếu trên phim. Phim đã tráng, gọi là **ảnh toàn ký** (hologram), là bản ghi của vân giao thoa này; vì hai chùm kết hợp nên nó lưu cả biên độ lẫn pha của sóng từ vật. Tái tạo ảnh (hình phải): một chùm tái tạo chiếu qua phim trong suốt, vân đã ghi làm nhiễu xạ chùm sáng, và người quan sát thấy một **ảnh ảo** phía sau ảnh toàn ký, ở đúng chỗ của vật, cùng một **ảnh thật** ở phía bên kia.""", 2),

S(29, ("Holography and interference patterns", "Kỹ thuật toàn ký và vân giao thoa"),
  r"""Why it works, with the simplest object: a point $P$ lit together with a plane reference wave (left figure). At a film point $Q$ at distance $r_m$ from $O$, the spherical wave from $P$ has travelled $b_m=\sqrt{b_0^2+r_m^2}$; it is in phase with the plane wave when $b_m-b_0=m\lambda$. Solving: $r_m^2=2m\lambda b_0+m^2\lambda^2$, and since $m\lambda\ll b_0$, $r_m\approx\sqrt{2m\lambda b_0}$ (the slide writes "=", but it is this approximation). The film records bright rings whose radii grow like $\sqrt m$, closer and closer together: a Fresnel zone plate. Lit by a plane wave (middle figure), the developed print diffracts it into a wave converging to $P'$ (the real image) and a wave diverging as if from $P$ (the virtual image). A real hologram is a superposition of such ring patterns, one per object point; the two photos of the same coin hologram from different angles show that the image is truly three-dimensional (parallax).""",
  r"""Vì sao nó hoạt động, với vật đơn giản nhất: một điểm $P$ được chiếu cùng với một sóng phẳng tham chiếu (hình trái). Tại điểm $Q$ trên phim cách $O$ một khoảng $r_m$, sóng cầu từ $P$ đi được quãng đường $b_m=\sqrt{b_0^2+r_m^2}$; nó cùng pha với sóng phẳng khi $b_m-b_0=m\lambda$. Giải ra: $r_m^2=2m\lambda b_0+m^2\lambda^2$, và vì $m\lambda\ll b_0$ nên $r_m\approx\sqrt{2m\lambda b_0}$ (slide viết dấu "=", nhưng thực chất là phép gần đúng này). Phim ghi lại các vòng sáng có bán kính tăng theo $\sqrt m$, ngày càng sít nhau: đó là một bản đới Fresnel. Khi chiếu sóng phẳng vào (hình giữa), bản in đã tráng làm nhiễu xạ nó thành một sóng hội tụ về $P'$ (ảnh thật) và một sóng phân kỳ như thể phát ra từ $P$ (ảnh ảo). Một ảnh toàn ký thực là sự chồng chất của các hệ vòng như vậy, mỗi hệ ứng với một điểm của vật; hai ảnh chụp cùng một ảnh toàn ký các đồng xu từ hai góc khác nhau cho thấy ảnh thực sự là ba chiều (thị sai).""", 2,
  ex=[E(r"""For a point object at $b_0=20.0$ cm and a $633$ nm laser, find the radii of the first ($m=1$) and the 100th ($m=100$) bright rings on the film, and the spacing between neighbouring rings near $m=100$.""",
        r"""Với vật điểm ở $b_0=20{,}0$ cm và laser $633$ nm, tìm bán kính vòng sáng thứ nhất ($m=1$) và thứ 100 ($m=100$) trên phim, và khoảng cách giữa hai vòng kề nhau gần $m=100$.""",
        (r"""$r_1=0.503$ mm, $r_{100}=5.03$ mm, spacing $\approx25\ \mu\text{m}$""", r"""$r_1=0{,}503$ mm, $r_{100}=5{,}03$ mm, khoảng cách giữa hai vòng $\approx25\ \mu\text{m}$"""),
        r"""$r_m\approx\sqrt{2m\lambda b_0}$. $r_1=\sqrt{2(633\times10^{-9})(0.200)}=5.03\times10^{-4}$ m. $r_{100}=\sqrt{100}\,r_1=5.03$ mm. Spacing: $r_{101}-r_{100}=r_1(\sqrt{101}-10)=0.503\text{ mm}\times0.0499=2.5\times10^{-5}$ m. The 100th ring is only 10 times farther out than the first, so the rings crowd together.""",
        r"""$r_m\approx\sqrt{2m\lambda b_0}$. $r_1=\sqrt{2(633\times10^{-9})(0{,}200)}=5{,}03\times10^{-4}$ m. $r_{100}=\sqrt{100}\,r_1=5{,}03$ mm. Khoảng cách: $r_{101}-r_{100}=r_1(\sqrt{101}-10)=0{,}503\text{ mm}\times0{,}0499=2{,}5\times10^{-5}$ m. Vòng thứ 100 chỉ xa hơn vòng thứ nhất 10 lần, nên các vòng ngày càng sít nhau.""",
        chk=["rel(sqrt(2*633e-9*0.2), 5.03e-4, 2e-3)", "rel(sqrt(2*100*633e-9*0.2), 5.03e-3, 2e-3)",
             "rel(sqrt(2*633e-9*0.2)*(sqrt(101) - 10), 2.5e-5, 1e-2)"])]),

S(30, ("Closing slide", "Slide kết thúc"),
  r"""Closing slide with a quote from Paulo Coelho's *The Alchemist*. Summary of the chapter in four formulas: $a\sin\theta=m\lambda$ (single-slit **dark** fringes), $d\sin\theta=m\lambda$ (grating **bright** lines, with $R=Nm$), $2d\sin\theta=m\lambda$ (Bragg, angle from the planes), and $\sin\theta_1=1.22\lambda/D$ (circular aperture, Rayleigh's criterion).""",
  r"""Slide kết thúc với câu trích từ *Nhà giả kim* của Paulo Coelho. Tóm tắt chương bằng bốn công thức: $a\sin\theta=m\lambda$ (vân **tối** của khe đơn), $d\sin\theta=m\lambda$ (vạch **sáng** của cách tử, với $R=Nm$), $2d\sin\theta=m\lambda$ (Bragg, góc đo từ mặt phẳng mạng), và $\sin\theta_1=1{,}22\lambda/D$ (lỗ tròn, tiêu chuẩn Rayleigh).""", 1),
]
