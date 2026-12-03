# -*- coding: utf-8 -*-
"""Physics II, Lecture L06 (Part B slides 24-40 of 52): magnetic fields of currents. Field lines and right-hand rules, field of a moving
charge, the Biot-Savart law (straight wire, circular arc, loop on its axis), Gauss' law for magnetism, Ampere's law and its applications
(straight wire inside and outside, solenoid, toroid)."""
from lec_lib import S, E

LECTURE = dict(id="L06", pages=17,
    title=("Magnetic fields of currents: Biot–Savart law and Ampère's law", "Từ trường của dòng điện: định luật Biot–Savart và định luật Ampère"),
    chapter="Chapter 6 · Magnetic fields of currents (Part B slides 24–40 of 52) · Chương 6 · Từ trường của dòng điện (slide 24–40 trên 52)",
    books="Halliday ch. 29 · Young and Freedman ch. 28",
    intro=(r"""Chapter 5 took the magnetic field as given and computed the force on charges and currents. This lecture answers the opposite question: **where does a magnetic field come from?** The answer: from moving charges, that is, from currents.

- Slides 24–25: the shape of the field lines of a straight wire, a loop and a solenoid, and the **right-hand rules** for their directions ($\odot$ out of the page, $\otimes$ into the page).
- Slides 26–28: the field of a moving point charge, then the **Biot–Savart law** for a current element.
- Slides 29–31: the three worked examples every student must be able to redo: the **long straight wire**, the **circular arc** at its centre, the **circular loop** on its axis.
- Slide 32: **Gauss' law for magnetism** (there is no magnetic monopole).
- Slides 33–35: **Ampère's law**, its sign rule and a method for using it.
- Slides 36–40: applications of Ampère's law: the straight wire (outside, and inside as an extension), the **solenoid** and the **toroid**.

Teaching plan: settle the directions first (right-hand rules, $\odot$ and $\otimes$). Then present Biot–Savart as "Coulomb's law with a cross product" and integrate with the help of symmetry. Then show that Ampère's law gives the wire result in three lines, and use it whenever the symmetry allows. Keep a table on the board: wire $\mu_0I/2\pi r$, loop centre $\mu_0I/2R$, arc $\mu_0I\phi/4\pi R$, solenoid $\mu_0nI$, toroid $\mu_0NI/2\pi r$. Mixing up these five formulas is the main source of lost marks in the final exam.""",
           r"""Chương 5 coi từ trường là cho trước và tính lực tác dụng lên điện tích và dòng điện. Bài này trả lời câu hỏi ngược lại: **từ trường sinh ra từ đâu?** Câu trả lời: từ các điện tích chuyển động, tức là từ dòng điện.

- Slide 24–25: hình dạng đường sức từ của dây thẳng, vòng dây và ống dây, cùng các **quy tắc bàn tay phải** để xác định chiều ($\odot$ hướng ra khỏi trang, $\otimes$ hướng vào trang).
- Slide 26–28: từ trường của một điện tích điểm chuyển động, rồi **định luật Biot–Savart** cho một phần tử dòng điện.
- Slide 29–31: ba ví dụ mẫu mà bạn phải tự làm lại được: **dây thẳng dài**, **cung tròn** tại tâm của nó, **vòng dây tròn** trên trục của nó.
- Slide 32: **định luật Gauss cho từ trường** (không tồn tại đơn cực từ).
- Slide 33–35: **định luật Ampère**, quy tắc dấu và phương pháp áp dụng.
- Slide 36–40: ứng dụng định luật Ampère: dây thẳng (bên ngoài, và bên trong như phần mở rộng), **ống dây (solenoid)** và **cuộn dây hình xuyến (toroid)**.

Kế hoạch giảng: chốt chiều trước (quy tắc bàn tay phải, $\odot$ và $\otimes$). Sau đó trình bày Biot–Savart như "định luật Coulomb có thêm tích có hướng" và lấy tích phân nhờ tính đối xứng. Rồi cho thấy định luật Ampère cho kết quả của dây thẳng chỉ trong ba dòng, và dùng nó mỗi khi tính đối xứng cho phép. Giữ một bảng trên bảng đen: dây thẳng $\mu_0I/2\pi r$, tâm vòng dây $\mu_0I/2R$, cung tròn $\mu_0I\phi/4\pi R$, ống dây $\mu_0nI$, toroid $\mu_0NI/2\pi r$. Nhầm lẫn giữa năm công thức này là nguyên nhân mất điểm chính trong bài thi cuối kỳ."""))

SLIDES = [
S(24, ("Field around a straight wire; the right-hand rule", "Từ trường quanh dây dẫn thẳng; quy tắc bàn tay phải"),
  r"""We start the new part: currents **create** magnetic fields. Look at the photo: the field lines around a long straight wire are **concentric circles** centred on the wire, lying in planes perpendicular to it. At every point $\vec B$ is tangent to the circle: perpendicular to the current and perpendicular to the radius. It is never radial (unlike $\vec E$ of a charged wire) and never along the wire.

Notation for drawings: $\odot$ is the tip of an arrow coming **out of the page** towards you, $\otimes$ is the tail of an arrow going **into the page**.

**Right-hand rule (grip rule):** hold the wire with the right thumb along the current; the curled fingers give the sense in which the field lines circulate. In the figure the current goes up, so $\vec B$ comes out of the page on the left of the wire and goes into the page on the right. Classic mistake: confusing this "source" rule with the force rule $\vec F=q\vec v\times\vec B$ of Chapter 5.""",
  r"""Ta bắt đầu phần mới: dòng điện **tạo ra** từ trường. Nhìn ảnh: đường sức từ quanh một dây thẳng dài là những **đường tròn đồng tâm** có tâm nằm trên dây, nằm trong các mặt phẳng vuông góc với dây. Tại mọi điểm $\vec B$ tiếp tuyến với đường tròn: vuông góc với dòng điện và vuông góc với bán kính. Nó không bao giờ hướng theo bán kính (khác với $\vec E$ của dây tích điện) và không bao giờ dọc theo dây.

Ký hiệu khi vẽ: $\odot$ là mũi tên **đi ra khỏi trang** về phía bạn, $\otimes$ là đuôi mũi tên **đi vào trang**.

**Quy tắc bàn tay phải (quy tắc nắm tay):** nắm dây sao cho ngón cái phải chỉ theo chiều dòng điện; các ngón tay khum lại cho chiều của đường sức từ. Trong hình dòng điện hướng lên, nên $\vec B$ đi ra khỏi trang ở bên trái dây và đi vào trang ở bên phải. Lỗi kinh điển: nhầm quy tắc "nguồn" này với quy tắc lực $\vec F=q\vec v\times\vec B$ của Chương 5.""", 3,
  why=(r"""Every direction question in this chapter (wires, arcs, loops, solenoids, the net field of several wires) is decided by this rule, and direction is often half of the marks.""",
       r"""Mọi câu hỏi về chiều trong chương này (dây thẳng, cung tròn, vòng dây, ống dây, từ trường tổng hợp của nhiều dây) đều được quyết định bằng quy tắc này, và phần chiều thường chiếm một nửa số điểm."""),
  ex=[E(r"""A long straight wire lies in the plane of the page and carries a current to the right. What is the direction of $\vec B$ (a) at a point of the page just above the wire, (b) at a point just below it?""",
        r"""Một dây thẳng dài nằm trong mặt phẳng trang giấy, mang dòng điện chạy sang phải. Chiều của $\vec B$ là gì (a) tại một điểm trên trang ngay phía trên dây, (b) tại một điểm ngay phía dưới dây?""",
        (r"""(a) out of the page $\odot$; (b) into the page $\otimes$""", r"""(a) ra khỏi trang $\odot$; (b) vào trang $\otimes$"""),
        r"""Thumb to the right, fingers curl around the wire: above the wire they come towards you, below the wire they go away. Check with the cross product: current $\hat x$, point above means $\hat r=\hat y$, $\hat x\times\hat y=\hat z$ (out); below, $\hat x\times(-\hat y)=-\hat z$ (in).""",
        r"""Ngón cái chỉ sang phải, các ngón tay cuộn quanh dây: phía trên dây chúng đi về phía bạn, phía dưới dây chúng đi ra xa. Kiểm tra bằng tích có hướng: dòng điện theo $\hat x$, điểm phía trên có $\hat r=\hat y$, $\hat x\times\hat y=\hat z$ (ra); phía dưới, $\hat x\times(-\hat y)=-\hat z$ (vào).""")]),

S(25, ("Field of a circular loop and of a solenoid", "Từ trường của vòng dây tròn và của ống dây"),
  r"""Bend the wire into a loop. Applying the grip rule to each small piece (left photo), all the field lines pass through the inside of the loop in the **same** direction. In the middle drawing the current is counterclockwise, so the field is $\odot$ (out of the page) inside the loop and $\otimes$ outside, where the lines come back.

For loops and coils the **second form of the right-hand rule** is easier: curl the fingers along the current in the turns; the thumb gives $\vec B$ **inside** the coil, and it points to the **north** end. A loop or a solenoid behaves like a **bar magnet** (bottom right): outside, the lines leave the N end and enter the S end; inside, they go from S to N, so every line is closed. We will meet this again with Gauss' law (slide 32). Small wording point: it is the **field** of a loop that is similar to the field of a bar magnet.""",
  r"""Uốn dây thành một vòng. Áp dụng quy tắc nắm tay cho từng đoạn nhỏ (ảnh bên trái), mọi đường sức từ đi qua phía trong vòng dây theo **cùng** một chiều. Trong hình giữa, dòng điện ngược chiều kim đồng hồ, nên từ trường là $\odot$ (ra khỏi trang) bên trong vòng và $\otimes$ bên ngoài, nơi các đường sức quay lại.

Với vòng dây và cuộn dây, **dạng thứ hai của quy tắc bàn tay phải** tiện hơn: khum các ngón tay theo chiều dòng điện trong các vòng; ngón cái chỉ chiều $\vec B$ **bên trong** cuộn dây, và chỉ về đầu **bắc**. Một vòng dây hay một ống dây hoạt động như một **nam châm thẳng** (hình dưới bên phải): bên ngoài, đường sức đi ra ở đầu N và đi vào ở đầu S; bên trong, chúng đi từ S sang N, nên mọi đường sức đều khép kín. Ta sẽ gặp lại điều này ở định luật Gauss (slide 32). Lưu ý nhỏ về câu chữ: chính **từ trường** của vòng dây giống từ trường của nam châm thẳng.""", 2,
  ex=[E(r"""A circular loop lies in the plane of the page and carries a **clockwise** current. (a) What is the direction of $\vec B$ at its centre? (b) Which face of the loop, the one facing you or the one facing away, acts as the north pole?""",
        r"""Một vòng dây tròn nằm trong mặt phẳng trang giấy, mang dòng điện **cùng chiều kim đồng hồ**. (a) Chiều của $\vec B$ tại tâm là gì? (b) Mặt nào của vòng dây, mặt hướng về phía bạn hay mặt quay ra xa, đóng vai trò cực bắc?""",
        (r"""(a) into the page $\otimes$; (b) the face away from you is N (the face towards you is S)""", r"""(a) vào trang $\otimes$; (b) mặt quay ra xa bạn là N (mặt hướng về bạn là S)"""),
        r"""Curl the right-hand fingers clockwise: the thumb points into the page, so $\vec B$ at the centre is $\otimes$. Field lines leave a magnet at its north pole, and inside the loop they travel into the page, so they leave through the back face: the back face is N and the face towards you is S.""",
        r"""Khum các ngón tay phải theo chiều kim đồng hồ: ngón cái chỉ vào trang, nên $\vec B$ tại tâm là $\otimes$. Đường sức rời nam châm ở cực bắc, và bên trong vòng dây chúng đi vào trang, nên chúng ra ở mặt sau: mặt sau là N và mặt hướng về bạn là S.""")]),

S(26, ("Field of a moving point charge", "Từ trường của một điện tích điểm chuyển động"),
  r"""The basic source: a point charge $q$ moving with velocity $\vec v$ produces at point $P$
$$\vec B=\frac{\mu_0}{4\pi}\,\frac{q\,\vec v\times\hat r}{r^2}=\frac{\mu_0}{4\pi}\,\frac{q\,\vec v\times\vec r}{r^3},$$
where $\vec r$ goes **from the charge to the field point** and $\mu_0=4\pi\times10^{-7}\ \text{T}\cdot\text{m/A}$ is the permeability of free space. So $\mu_0/4\pi=10^{-7}$ plays the role that $k=1/4\pi\varepsilon_0$ played in electrostatics.

- **Magnitude:** $B=\dfrac{\mu_0}{4\pi}\dfrac{|q|v\sin\theta}{r^2}$: inverse square like Coulomb, maximum when $P$ is perpendicular to the motion ($\theta=90^\circ$), zero on the line of motion ($\theta=0^\circ$ or $180^\circ$).
- **Direction:** $\vec v\times\hat r$ by the right hand, reversed if $q\lt 0$. In the figure $\vec v$ points up-right and $\hat r$ down-right, so for $q\gt 0$ the field at $P$ is $\otimes$.
- **Unit:** tesla, $1\ \text{T}=1\ \text{N}/(\text{C}\cdot\text{m/s})=1\ \text{N}/(\text{A}\cdot\text{m})$; $1\ \text{T}=10^4$ G. Earth's field is about $50\ \mu\text{T}=0.5$ G.""",
  r"""Nguồn cơ bản: một điện tích điểm $q$ chuyển động với vận tốc $\vec v$ tạo ra tại điểm $P$
$$\vec B=\frac{\mu_0}{4\pi}\,\frac{q\,\vec v\times\hat r}{r^2}=\frac{\mu_0}{4\pi}\,\frac{q\,\vec v\times\vec r}{r^3},$$
trong đó $\vec r$ đi **từ điện tích đến điểm khảo sát** và $\mu_0=4\pi\times10^{-7}\ \text{T}\cdot\text{m/A}$ là độ từ thẩm của chân không. Như vậy $\mu_0/4\pi=10^{-7}$ đóng vai trò mà $k=1/4\pi\varepsilon_0$ đã đóng trong tĩnh điện.

- **Độ lớn:** $B=\dfrac{\mu_0}{4\pi}\dfrac{|q|v\sin\theta}{r^2}$: tỉ lệ nghịch với bình phương khoảng cách như Coulomb, cực đại khi $P$ nằm vuông góc với phương chuyển động ($\theta=90^\circ$), bằng không trên đường chuyển động ($\theta=0^\circ$ hoặc $180^\circ$).
- **Chiều:** $\vec v\times\hat r$ theo bàn tay phải, đảo ngược nếu $q\lt 0$. Trong hình $\vec v$ hướng lên bên phải và $\hat r$ hướng xuống bên phải, nên với $q\gt 0$ từ trường tại $P$ là $\otimes$.
- **Đơn vị:** tesla, $1\ \text{T}=1\ \text{N}/(\text{C}\cdot\text{m/s})=1\ \text{N}/(\text{A}\cdot\text{m})$; $1\ \text{T}=10^4$ G. Từ trường Trái Đất khoảng $50\ \mu\text{T}=0{,}5$ G.""", 3,
  why=(r"""Every later formula (Biot–Savart, wire, loop) is this one with $q\vec v$ replaced by $i\,d\vec l$. Exam traps: $\hat r$ points from source to field point, and a negative charge reverses $\vec B$.""",
       r"""Mọi công thức sau này (Biot–Savart, dây thẳng, vòng dây) đều là công thức này với $q\vec v$ được thay bằng $i\,d\vec l$. Bẫy trong đề thi: $\hat r$ hướng từ nguồn đến điểm khảo sát, và điện tích âm làm đảo chiều $\vec B$."""),
  ex=[E(r"""A charge $q=-3.0\ \mu\text{C}$ moves along $+x$ at $5.0\times10^5$ m/s. At the instant it passes the origin, find $\vec B$ at (a) $(0,\ 0.40\ \text{m},\ 0)$, (b) $(0.40\ \text{m},\ 0,\ 0)$, (c) $(0.40\ \text{m},\ 0.40\ \text{m},\ 0)$. (cf. Young and Freedman ch. 28, exercise 28.5, numbers changed)""",
        r"""Một điện tích $q=-3{,}0\ \mu\text{C}$ chuyển động theo chiều $+x$ với tốc độ $5{,}0\times10^5$ m/s. Tại thời điểm nó đi qua gốc tọa độ, tìm $\vec B$ tại (a) $(0;\ 0{,}40\ \text{m};\ 0)$, (b) $(0{,}40\ \text{m};\ 0;\ 0)$, (c) $(0{,}40\ \text{m};\ 0{,}40\ \text{m};\ 0)$. (tham khảo Young và Freedman ch. 28, bài 28.5, đã đổi số)""",
        r"""(a) $-9.4\times10^{-7}\ \text{T}\ \hat k$; (b) $0$; (c) $-3.3\times10^{-7}\ \text{T}\ \hat k$""",
        r"""(a) $\hat r=\hat j$, $r=0.40$ m, $\hat i\times\hat j=\hat k$: $\vec B=10^{-7}\dfrac{(-3.0\times10^{-6})(5.0\times10^5)}{0.40^2}\hat k=-9.4\times10^{-7}\ \text{T}\ \hat k$ (into $-z$ because $q\lt 0$).

(b) The point is on the line of motion: $\theta=0$, $\vec v\times\hat r=0$, so $B=0$.

(c) $r=0.40\sqrt2=0.566$ m, $r^2=0.32\ \text{m}^2$, $\theta=45^\circ$: $B=10^{-7}\dfrac{(3.0\times10^{-6})(5.0\times10^5)\sin45^\circ}{0.32}=3.3\times10^{-7}$ T, again along $-\hat k$.""",
        r"""(a) $\hat r=\hat j$, $r=0{,}40$ m, $\hat i\times\hat j=\hat k$: $\vec B=10^{-7}\dfrac{(-3{,}0\times10^{-6})(5{,}0\times10^5)}{0{,}40^2}\hat k=-9{,}4\times10^{-7}\ \text{T}\ \hat k$ (hướng $-z$ vì $q\lt 0$).

(b) Điểm nằm trên đường chuyển động: $\theta=0$, $\vec v\times\hat r=0$, nên $B=0$.

(c) $r=0{,}40\sqrt2=0{,}566$ m, $r^2=0{,}32\ \text{m}^2$, $\theta=45^\circ$: $B=10^{-7}\dfrac{(3{,}0\times10^{-6})(5{,}0\times10^5)\sin45^\circ}{0{,}32}=3{,}3\times10^{-7}$ T, cũng theo $-\hat k$.""",
        chk=["rel(1e-7*3e-6*5e5/0.4**2, 9.4e-7, 1e-2)", "rel(1e-7*3e-6*5e5*sin(pi/4)/(2*0.4**2), 3.3e-7, 1e-2)"]),
      E(r"""In the Bohr model of hydrogen the electron moves on a circle of radius $5.3\times10^{-11}$ m at $2.2\times10^6$ m/s. What magnetic field does it produce at the nucleus? (cf. Young and Freedman ch. 28, exercise 28.2)""",
        r"""Trong mẫu Bohr của nguyên tử hydro, electron chuyển động trên đường tròn bán kính $5{,}3\times10^{-11}$ m với tốc độ $2{,}2\times10^6$ m/s. Electron tạo ra từ trường bao nhiêu tại hạt nhân? (tham khảo Young và Freedman ch. 28, bài 28.2)""",
        r"""$B\approx 12.5$ T""",
        r"""$\vec v\perp\vec r$, so $\sin\theta=1$: $B=\dfrac{\mu_0}{4\pi}\dfrac{ev}{r^2}=10^{-7}\times\dfrac{(1.602\times10^{-19})(2.2\times10^6)}{(5.3\times10^{-11})^2}=12.5$ T. A huge field, because $r$ is tiny and enters squared. Direction: for an electron moving clockwise in the page, the conventional current is counterclockwise, so $\vec B$ at the nucleus points out of the page.""",
        r"""$\vec v\perp\vec r$, nên $\sin\theta=1$: $B=\dfrac{\mu_0}{4\pi}\dfrac{ev}{r^2}=10^{-7}\times\dfrac{(1{,}602\times10^{-19})(2{,}2\times10^6)}{(5{,}3\times10^{-11})^2}=12{,}5$ T. Một từ trường rất lớn, vì $r$ rất nhỏ và xuất hiện dưới dạng bình phương. Chiều: nếu electron chuyển động cùng chiều kim đồng hồ trong mặt phẳng trang, dòng điện quy ước ngược chiều kim đồng hồ, nên $\vec B$ tại hạt nhân hướng ra khỏi trang.""",
        chk="rel(1e-7*E_CH*2.2e6/(5.3e-11)**2, 12.5, 1e-2)")]),

S(27, ("A single moving charge: where the field is zero and where it is largest", "Một điện tích chuyển động: nơi từ trường bằng không và nơi lớn nhất"),
  r"""Read the figure with the formula of the previous slide. $P_0$ (ahead) and $P_1$ (behind) lie on the line of motion, so $\theta=0^\circ$ or $180^\circ$ and $B=0$ there. $P_2$ and $P_3$ lie on the same dashed circle centred on $q$, so they have the same $r$; $P_3$ is at $\theta=90^\circ$ and gets the maximum, $P_2$ gets $B_3\sin\theta\lt B_3$.

The boxed sentence: as $q$ moves, $r$ and $\theta$ change for every fixed point, so the field of **one** charge changes in time: it is not a steady field. A wire carries a continuous stream of charges, and then the field at each point is constant in time. That is why the rest of the chapter works with **steady currents** (magnetostatics). Summary at the bottom: charges produce $\vec E$; **moving** charges produce, in addition, $\vec B$. (The formula is valid for $v\ll c$.)""",
  r"""Đọc hình bằng công thức của slide trước. $P_0$ (phía trước) và $P_1$ (phía sau) nằm trên đường chuyển động, nên $\theta=0^\circ$ hoặc $180^\circ$ và tại đó $B=0$. $P_2$ và $P_3$ nằm trên cùng một đường tròn nét đứt có tâm tại $q$, nên có cùng $r$; $P_3$ ở $\theta=90^\circ$ và có giá trị cực đại, $P_2$ có $B_3\sin\theta\lt B_3$.

Câu đóng khung: khi $q$ chuyển động, $r$ và $\theta$ thay đổi đối với mọi điểm cố định, nên từ trường của **một** điện tích biến đổi theo thời gian: nó không phải là từ trường dừng. Một dây dẫn mang một dòng điện tích liên tục, khi đó từ trường tại mỗi điểm không đổi theo thời gian. Vì vậy phần còn lại của chương làm việc với **dòng điện không đổi** (tĩnh từ học). Tóm tắt ở cuối slide: điện tích tạo ra $\vec E$; điện tích **chuyển động** tạo thêm $\vec B$. (Công thức đúng khi $v\ll c$.)""", 2,
  ex=[E(r"""In the figure of slide 27, suppose $P_3$ is at $\theta=90^\circ$ and $P_2$, on the same circle, at $\theta=45^\circ$ from the velocity. What is the ratio $B(P_2)/B(P_3)$?""",
        r"""Trong hình của slide 27, giả sử $P_3$ ở $\theta=90^\circ$ và $P_2$, trên cùng đường tròn, ở $\theta=45^\circ$ so với vận tốc. Tỉ số $B(P_2)/B(P_3)$ bằng bao nhiêu?""",
        r"""$B(P_2)/B(P_3)=\sin45^\circ\approx0.707$""",
        r"""Same $q$, $v$ and $r$, so $B\propto\sin\theta$: $\dfrac{B_2}{B_3}=\dfrac{\sin45^\circ}{\sin90^\circ}=0.707$.""",
        r"""Cùng $q$, $v$ và $r$, nên $B\propto\sin\theta$: $\dfrac{B_2}{B_3}=\dfrac{\sin45^\circ}{\sin90^\circ}=0{,}707$.""",
        chk="rel(sin(45*pi/180)/sin(90*pi/180), 0.707, 1e-3)")]),

S(28, ("From moving charge to current element: the Biot–Savart law", "Từ điện tích chuyển động đến phần tử dòng điện: định luật Biot–Savart"),
  r"""Now replace the single charge by the charge $dq$ inside a short piece of wire. In a time $dt$ the charges move $ds=v\,dt$, so
$$dq\,\vec v=dq\,\frac{d\vec l}{dt}=i\,d\vec l,$$
the **current element**: $d\vec l$ has the length of the piece and points along the current. Substituting $q\vec v\to i\,d\vec l$:
$$d\vec B=\frac{\mu_0}{4\pi}\frac{i\,d\vec l\times\hat r}{r^2},\qquad \vec B=\frac{\mu_0}{4\pi}\int\frac{i\,d\vec l\times\hat r}{r^2}\quad\text{(Biot–Savart law).}$$
Point at the figure: $d\vec l$ to the right, $\hat r$ from the element down to $P$, so $d\vec l\times\hat r$ is $\otimes$, as drawn. Three properties to remember: $d\vec B$ is perpendicular to both $d\vec l$ and $\hat r$; $dB\propto\sin\theta$, so elements on the line through $P$ give nothing; and the integral is a **vector** sum, so use components and symmetry before integrating.""",
  r"""Bây giờ thay điện tích đơn lẻ bằng điện tích $dq$ trong một đoạn dây ngắn. Trong thời gian $dt$ các điện tích dịch chuyển $ds=v\,dt$, nên
$$dq\,\vec v=dq\,\frac{d\vec l}{dt}=i\,d\vec l,$$
đó là **phần tử dòng điện**: $d\vec l$ có độ dài bằng đoạn dây và hướng theo chiều dòng điện. Thay $q\vec v\to i\,d\vec l$:
$$d\vec B=\frac{\mu_0}{4\pi}\frac{i\,d\vec l\times\hat r}{r^2},\qquad \vec B=\frac{\mu_0}{4\pi}\int\frac{i\,d\vec l\times\hat r}{r^2}\quad\text{(Biot-Savart)}.$$
Chỉ vào hình: $d\vec l$ hướng sang phải, $\hat r$ đi từ phần tử xuống $P$, nên $d\vec l\times\hat r$ là $\otimes$, đúng như hình vẽ. Ba tính chất cần nhớ: $d\vec B$ vuông góc với cả $d\vec l$ và $\hat r$; $dB\propto\sin\theta$, nên các phần tử nằm trên đường thẳng đi qua $P$ không đóng góp gì; và tích phân là tổng **vectơ**, nên phải dùng thành phần và tính đối xứng trước khi tích phân.""", 3,
  why=(r"""The Biot–Savart law is the general tool for any current shape (finite segments, arcs, loops); exam problems on arcs and hairpins are solved element by element with it.""",
       r"""Định luật Biot–Savart là công cụ tổng quát cho mọi hình dạng dòng điện (đoạn hữu hạn, cung tròn, vòng dây); các bài thi về cung tròn và dây hình kẹp tóc được giải từng phần tử bằng nó."""),
  ex=[E(r"""A current element $i\,d\vec l$ with $i=2.0$ A and $dl=1.0$ mm lies at the origin, pointing along $+y$. Find $d\vec B$ (a) at the point $(3.0\ \text{cm},0,0)$, (b) at a point $3.0$ cm from the element on a line making $30^\circ$ with $+y$ (in the $xy$-plane, $x\gt 0$), (c) at $(0,3.0\ \text{cm},0)$.""",
        r"""Một phần tử dòng điện $i\,d\vec l$ với $i=2{,}0$ A và $dl=1{,}0$ mm nằm tại gốc tọa độ, hướng theo $+y$. Tìm $d\vec B$ (a) tại điểm $(3{,}0\ \text{cm};\ 0;\ 0)$, (b) tại một điểm cách phần tử $3{,}0$ cm trên đường thẳng hợp với $+y$ góc $30^\circ$ (trong mặt phẳng $xy$, $x\gt 0$), (c) tại $(0;\ 3{,}0\ \text{cm};\ 0)$.""",
        (r"""(a) $2.22\times10^{-7}$ T along $-\hat k$; (b) $1.11\times10^{-7}$ T along $-\hat k$; (c) $0$""", r"""(a) $2{,}22\times10^{-7}$ T theo $-\hat k$; (b) $1{,}11\times10^{-7}$ T theo $-\hat k$; (c) $0$"""),
        r"""$dB=10^{-7}\dfrac{i\,dl\sin\theta}{r^2}$ with $i\,dl=2.0\times10^{-3}\ \text{A}\cdot\text{m}$, $r^2=9.0\times10^{-4}\ \text{m}^2$.

(a) $\theta=90^\circ$: $dB=10^{-7}\times2.0\times10^{-3}/9.0\times10^{-4}=2.22\times10^{-7}$ T; direction $\hat j\times\hat i=-\hat k$.

(b) $\theta=30^\circ$: half of (a), $1.11\times10^{-7}$ T, still along $-\hat k$.

(c) $\theta=0$: the point is on the line of the element, $dB=0$.""",
        r"""$dB=10^{-7}\dfrac{i\,dl\sin\theta}{r^2}$ với $i\,dl=2{,}0\times10^{-3}\ \text{A}\cdot\text{m}$, $r^2=9{,}0\times10^{-4}\ \text{m}^2$.

(a) $\theta=90^\circ$: $dB=10^{-7}\times2{,}0\times10^{-3}/9{,}0\times10^{-4}=2{,}22\times10^{-7}$ T; chiều $\hat j\times\hat i=-\hat k$.

(b) $\theta=30^\circ$: bằng một nửa câu (a), $1{,}11\times10^{-7}$ T, vẫn theo $-\hat k$.

(c) $\theta=0$: điểm nằm trên đường thẳng chứa phần tử, $dB=0$.""",
        chk=["rel(1e-7*2.0*1e-3/0.03**2, 2.22e-7, 1e-2)", "rel(1e-7*2.0*1e-3*sin(30*pi/180)/0.03**2, 1.11e-7, 1e-2)"])]),

S(29, ("Example 1: the long straight wire by Biot–Savart", "Ví dụ 1: dây thẳng dài bằng định luật Biot–Savart"),
  r"""Set-up: the wire lies on the $x$-axis with current $I$ along $+x$; $P$ is at distance $a$ on the $y$-axis. For an element $d\vec l=dx\,\hat i$ at position $x$, the vector $\hat r$ points from the element up to $P$, and $d\vec l\times\hat r=dl\,\sin\theta\,\hat k$ for **every** element: all contributions point out of the page ($+\hat k$), nothing cancels, so we can add magnitudes.

Geometry: $r=\sqrt{x^2+a^2}$ and $\sin\theta=a/r$, so
$$B=\frac{\mu_0 I a}{4\pi}\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0 I a}{2\pi}\int_0^{\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0 I}{2\pi a},$$
using $\int_0^\infty dx/(x^2+a^2)^{3/2}=1/a^2$ (substitute $x=a\tan\varphi$, appendix 1). The field lines are circles around the wire (photo top right).

Remarks: (1) each element gives $1/r^2$, but the whole line gives $1/a$, not $1/a^2$; (2) handy number $\mu_0/2\pi=2\times10^{-7}\ \text{T}\cdot\text{m/A}$, so $1$ A at $1$ cm gives $20\ \mu\text{T}$; (3) the heading says "finite wire": the slide actually integrates from $-\infty$ to $+\infty$. For a finite wire from $x_1$ to $x_2$ the same integral gives $B=\dfrac{\mu_0I}{4\pi a}\left(\dfrac{x_2}{\sqrt{x_2^2+a^2}}-\dfrac{x_1}{\sqrt{x_1^2+a^2}}\right)$.""",
  r"""Thiết lập: dây nằm trên trục $x$ với dòng điện $I$ theo $+x$; $P$ ở khoảng cách $a$ trên trục $y$. Với phần tử $d\vec l=dx\,\hat i$ tại vị trí $x$, vectơ $\hat r$ hướng từ phần tử lên $P$, và $d\vec l\times\hat r=dl\,\sin\theta\,\hat k$ với **mọi** phần tử: mọi đóng góp đều hướng ra khỏi trang ($+\hat k$), không có gì triệt tiêu, nên ta có thể cộng độ lớn.

Hình học: $r=\sqrt{x^2+a^2}$ và $\sin\theta=a/r$, nên
$$B=\frac{\mu_0 I a}{4\pi}\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0 I a}{2\pi}\int_0^{\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0 I}{2\pi a},$$
dùng $\int_0^\infty dx/(x^2+a^2)^{3/2}=1/a^2$ (đổi biến $x=a\tan\varphi$, phụ lục 1). Đường sức là các đường tròn quanh dây (ảnh góc trên bên phải).

Nhận xét: (1) mỗi phần tử cho $1/r^2$, nhưng cả đường dây cho $1/a$, không phải $1/a^2$; (2) con số tiện dùng $\mu_0/2\pi=2\times10^{-7}\ \text{T}\cdot\text{m/A}$, nên $1$ A ở $1$ cm cho $20\ \mu\text{T}$; (3) tiêu đề ghi "dây hữu hạn": thực ra slide lấy tích phân từ $-\infty$ đến $+\infty$. Với dây hữu hạn từ $x_1$ đến $x_2$, cùng tích phân đó cho $B=\dfrac{\mu_0I}{4\pi a}\left(\dfrac{x_2}{\sqrt{x_2^2+a^2}}-\dfrac{x_1}{\sqrt{x_1^2+a^2}}\right)$.""", 3,
  why=(r"""$B=\mu_0I/2\pi a$ is the most used formula of the chapter: net field of several wires, zero-field points, force between parallel wires, flux through a loop beside a wire in Chapter 7.""",
       r"""$B=\mu_0I/2\pi a$ là công thức được dùng nhiều nhất của chương: từ trường tổng hợp của nhiều dây, điểm có từ trường bằng không, lực giữa hai dây song song, từ thông qua khung dây đặt cạnh dây dẫn ở Chương 7."""),
  ex=[E(r"""A surveyor uses a compass $6.0$ m below a power line carrying a steady $100$ A. (a) What field does the line produce at the compass? (b) If the line runs north–south and Earth's horizontal field there is $20\ \mu\text{T}$, by how many degrees is the needle deflected? (cf. Halliday ch. 29, problem 1)""",
        r"""Một người đo đạc dùng la bàn ở $6{,}0$ m bên dưới một đường dây điện mang dòng không đổi $100$ A. (a) Đường dây tạo ra từ trường bao nhiêu tại la bàn? (b) Nếu đường dây chạy theo hướng bắc–nam và thành phần nằm ngang của từ trường Trái Đất ở đó là $20\ \mu\text{T}$, kim la bàn bị lệch bao nhiêu độ? (tham khảo Halliday ch. 29, bài 1)""",
        (r"""(a) $3.33\ \mu\text{T}$; (b) about $9.5^\circ$""", r"""(a) $3{,}33\ \mu\text{T}$; (b) khoảng $9{,}5^\circ$"""),
        r"""(a) $B=\dfrac{\mu_0I}{2\pi a}=\dfrac{(2\times10^{-7})(100)}{6.0}=3.33\times10^{-6}$ T, that is $17\%$ of Earth's horizontal field: not negligible.

(b) Below a north–south line the wire's field is horizontal and east–west, perpendicular to Earth's field. The needle follows the resultant: $\tan\alpha=3.33/20$, $\alpha=9.5^\circ$.""",
        r"""(a) $B=\dfrac{\mu_0I}{2\pi a}=\dfrac{(2\times10^{-7})(100)}{6{,}0}=3{,}33\times10^{-6}$ T, tức là $17\%$ thành phần nằm ngang của từ trường Trái Đất: không thể bỏ qua.

(b) Bên dưới một đường dây bắc–nam, từ trường của dây nằm ngang theo hướng đông–tây, vuông góc với từ trường Trái Đất. Kim la bàn chỉ theo từ trường tổng hợp: $\tan\alpha=3{,}33/20$, $\alpha=9{,}5^\circ$.""",
        chk=["rel(2e-7*100/6.0, 3.33e-6, 1e-2)", "rel(atan(2e-7*100/6.0/20e-6)*180/pi, 9.5, 1e-2)"]),
      E(r"""A straight segment of length $L=20$ cm carries $I=5.0$ A. Find $B$ at a point $a=5.0$ cm from its midpoint, on the perpendicular bisector, and compare with the infinite-wire formula. (cf. Halliday ch. 29, problem 14)""",
        r"""Một đoạn dây thẳng dài $L=20$ cm mang dòng $I=5{,}0$ A. Tìm $B$ tại một điểm cách trung điểm của đoạn dây $a=5{,}0$ cm, trên đường trung trực, và so sánh với công thức của dây dài vô hạn. (tham khảo Halliday ch. 29, bài 14)""",
        (r"""$B=1.79\times10^{-5}$ T, i.e. $89\%$ of the infinite-wire value $2.0\times10^{-5}$ T""", r"""$B=1{,}79\times10^{-5}$ T, tức là $89\%$ giá trị của dây vô hạn $2{,}0\times10^{-5}$ T"""),
        r"""Integrate from $x_1=-L/2$ to $x_2=+L/2$: $B=\dfrac{\mu_0I}{4\pi a}\cdot\dfrac{2(L/2)}{\sqrt{(L/2)^2+a^2}}=\dfrac{10^{-7}\times5.0}{0.050}\times\dfrac{2\times0.10}{\sqrt{0.010+0.0025}}=10^{-5}\times1.789=1.79\times10^{-5}$ T. The infinite wire would give $\mu_0I/2\pi a=2\times10^{-7}\times5.0/0.050=2.0\times10^{-5}$ T; the ratio is $0.894$.""",
        r"""Lấy tích phân từ $x_1=-L/2$ đến $x_2=+L/2$: $B=\dfrac{\mu_0I}{4\pi a}\cdot\dfrac{2(L/2)}{\sqrt{(L/2)^2+a^2}}=\dfrac{10^{-7}\times5{,}0}{0{,}050}\times\dfrac{2\times0{,}10}{\sqrt{0{,}010+0{,}0025}}=10^{-5}\times1{,}789=1{,}79\times10^{-5}$ T. Dây vô hạn sẽ cho $\mu_0I/2\pi a=2\times10^{-7}\times5{,}0/0{,}050=2{,}0\times10^{-5}$ T; tỉ số là $0{,}894$.""",
        chk=["rel(1e-7*5*0.05*integrate(1/(x**2 + Rational(1, 400))**Rational(3, 2), (x, -Rational(1, 10), Rational(1, 10))), 1.79e-5, 1e-2)",
             "rel(1.79e-5/(2e-7*5/0.05), 0.894, 1e-2)"]),
      E(r"""Prove the integral of appendix 1: $\displaystyle\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{2}{a^2}$ for $a\gt 0$.""",
        r"""Chứng minh tích phân ở phụ lục 1: $\displaystyle\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{2}{a^2}$ với $a\gt 0$.""",
        r"""$2/a^2$""",
        r"""Put $x=a\tan\varphi$, $dx=a\sec^2\varphi\,d\varphi$, $x^2+a^2=a^2\sec^2\varphi$, so $(x^2+a^2)^{3/2}=a^3\sec^3\varphi$. The integral becomes $\dfrac1{a^2}\displaystyle\int_{-\pi/2}^{\pi/2}\cos\varphi\,d\varphi=\dfrac{1}{a^2}\left[\sin\varphi\right]_{-\pi/2}^{\pi/2}=\dfrac{2}{a^2}$. Then $B=\dfrac{\mu_0Ia}{4\pi}\cdot\dfrac{2}{a^2}=\dfrac{\mu_0I}{2\pi a}$.""",
        r"""Đặt $x=a\tan\varphi$, $dx=a\sec^2\varphi\,d\varphi$, $x^2+a^2=a^2\sec^2\varphi$, nên $(x^2+a^2)^{3/2}=a^3\sec^3\varphi$. Tích phân trở thành $\dfrac1{a^2}\displaystyle\int_{-\pi/2}^{\pi/2}\cos\varphi\,d\varphi=\dfrac{1}{a^2}\left[\sin\varphi\right]_{-\pi/2}^{\pi/2}=\dfrac{2}{a^2}$. Khi đó $B=\dfrac{\mu_0Ia}{4\pi}\cdot\dfrac{2}{a^2}=\dfrac{\mu_0I}{2\pi a}$.""",
        chk=["same(integrate(1/(x**2 + 9)**Rational(3, 2), (x, -oo, oo)), Rational(2, 9))",
             "same(integrate(cos(x), (x, -pi/2, pi/2)), 2)"])]),

S(30, ("Example 2: field at the centre of a circular arc", "Ví dụ 2: từ trường tại tâm của một cung tròn"),
  r"""The wire has three parts: the straight lead $A'A$ (1), the arc $AC$ of radius $R$ and angle $\theta$ (2), the straight lead $CC'$ (3). Both leads point along radii through $O$, so on them $d\vec l$ is parallel or antiparallel to $\hat r$ and $d\vec l\times\hat r=0$: **the straight leads give nothing at $O$**.

On the arc every element is at the same distance $R$ and perpendicular to $\hat r$, with $dl=R\,d\theta$. The current runs down the arc (clockwise as drawn), so $d\vec l\times\hat r=R\,d\theta\,(-\hat k)$ for every element and the contributions add:
$$\vec B=\int_0^{\theta}\frac{\mu_0}{4\pi}\frac{i\,d\theta}{R}(-\hat k)=\frac{\mu_0 i\theta}{4\pi R}(-\hat k),\qquad \text{full circle } (\theta=2\pi):\ B=\frac{\mu_0 i}{2R}.$$
$\theta$ **must be in radians**. Two notes on the slide: the line "$\vec B$ at P is in the $\hat k$ direction" is copied from Example 1; here the point is $O$ and the field is along $-\hat k$ (into the page), as the final formula on the slide shows. And the "$\sin\theta$" in the cross-product line is the sine of the $90^\circ$ angle between $d\vec l$ and $\hat r$ (equal to 1), not of the arc angle $\theta$.""",
  r"""Dây gồm ba phần: đoạn thẳng $A'A$ (1), cung $AC$ bán kính $R$ và góc $\theta$ (2), đoạn thẳng $CC'$ (3). Cả hai đoạn thẳng đều nằm dọc theo bán kính đi qua $O$, nên trên chúng $d\vec l$ song song hoặc ngược chiều với $\hat r$ và $d\vec l\times\hat r=0$: **các đoạn thẳng không đóng góp gì tại $O$**.

Trên cung, mọi phần tử đều cách $O$ cùng một khoảng $R$ và vuông góc với $\hat r$, với $dl=R\,d\theta$. Dòng điện chạy xuống dọc theo cung (cùng chiều kim đồng hồ như hình vẽ), nên $d\vec l\times\hat r=R\,d\theta\,(-\hat k)$ với mọi phần tử và các đóng góp cộng lại:
$$\vec B=\int_0^{\theta}\frac{\mu_0}{4\pi}\frac{i\,d\theta}{R}(-\hat k)=\frac{\mu_0 i\theta}{4\pi R}(-\hat k),\qquad \text{full circle } (\theta=2\pi):\ B=\frac{\mu_0 i}{2R}.$$
$\theta$ **phải tính bằng radian**. Hai lưu ý về slide: dòng "$\vec B$ tại P theo chiều $\hat k$" được chép lại từ Ví dụ 1; ở đây điểm khảo sát là $O$ và từ trường theo $-\hat k$ (vào trang), đúng như công thức cuối cùng trên slide. Và "$\sin\theta$" trong dòng tích có hướng là sin của góc $90^\circ$ giữa $d\vec l$ và $\hat r$ (bằng 1), không phải của góc cung $\theta$.""", 3,
  why=(r"""Arc-plus-straight-lead circuits (semicircles, quarter circles, hairpins) are a favourite final-exam problem; the key steps are "radial leads give zero" and "angle in radians".""",
       r"""Mạch gồm cung tròn và đoạn thẳng (nửa vòng tròn, một phần tư vòng, dây kẹp tóc) là dạng bài thi cuối kỳ được ưa chuộng; các bước then chốt là "đoạn thẳng hướng tâm cho không" và "góc tính bằng radian"."""),
  ex=[E(r"""A circuit like the one on slide 30 has an arc of radius $R=4.0$ cm and angle $120^\circ$ with radial straight leads, and carries $i=3.0$ A clockwise. Find the magnitude and direction of $\vec B$ at the centre $O$.""",
        r"""Một mạch giống slide 30 có cung bán kính $R=4{,}0$ cm, góc $120^\circ$, với các đoạn thẳng hướng tâm, mang dòng $i=3{,}0$ A cùng chiều kim đồng hồ. Tìm độ lớn và chiều của $\vec B$ tại tâm $O$.""",
        (r"""$B=1.57\times10^{-5}\ \text{T}=15.7\ \mu\text{T}$, into the page""", r"""$B=1{,}57\times10^{-5}\ \text{T}=15{,}7\ \mu\text{T}$, hướng vào trang"""),
        r"""Radial leads: zero. Arc: $\theta=120^\circ=2\pi/3$ rad, $B=\dfrac{\mu_0i\theta}{4\pi R}=10^{-7}\times\dfrac{3.0\times(2\pi/3)}{0.040}=1.57\times10^{-5}$ T. Clockwise current: curl the fingers clockwise, the thumb points into the page.""",
        r"""Các đoạn hướng tâm: bằng không. Cung: $\theta=120^\circ=2\pi/3$ rad, $B=\dfrac{\mu_0i\theta}{4\pi R}=10^{-7}\times\dfrac{3{,}0\times(2\pi/3)}{0{,}040}=1{,}57\times10^{-5}$ T. Dòng điện cùng chiều kim đồng hồ: khum các ngón tay theo chiều kim đồng hồ, ngón cái chỉ vào trang.""",
        chk="rel(1e-7*3.0*(120*pi/180)/0.04, 1.57e-5, 1e-2)"),
      E(r"""A long hairpin conductor is made of a semicircle of radius $R=5.0$ mm joined to two long parallel straight sections; it carries $i=10$ A. Find $B$ (a) at the centre $a$ of the semicircle, (b) at a point $b$ midway between the straight sections and very far from the semicircle. (cf. Halliday ch. 29, problem 5)""",
        r"""Một dây dẫn dài hình kẹp tóc gồm một nửa vòng tròn bán kính $R=5{,}0$ mm nối với hai đoạn thẳng dài song song; dây mang dòng $i=10$ A. Tìm $B$ (a) tại tâm $a$ của nửa vòng tròn, (b) tại điểm $b$ nằm giữa hai đoạn thẳng và rất xa nửa vòng tròn. (tham khảo Halliday ch. 29, bài 5)""",
        r"""(a) $1.03\times10^{-3}$ T; (b) $8.0\times10^{-4}$ T""",
        r"""(a) Semicircle ($\theta=\pi$): $\dfrac{\mu_0 i}{4R}=\dfrac{4\pi\times10^{-7}\times10}{4\times0.0050}=6.28\times10^{-4}$ T. Each straight section is a **semi-infinite** wire that ends level with $a$, at distance $R$: half of an infinite wire, $\dfrac{\mu_0 i}{4\pi R}$ each, so both together give $\dfrac{\mu_0 i}{2\pi R}=\dfrac{2\times10^{-7}\times10}{0.0050}=4.0\times10^{-4}$ T. The right-hand rule gives the same direction for all three parts (the current goes out along one leg and back along the other), so $B_a=6.28\times10^{-4}+4.0\times10^{-4}=1.03\times10^{-3}$ T.

(b) Far from the bend: two infinite antiparallel wires, each at distance $R$, fields in the same direction: $B_b=2\times\dfrac{\mu_0 i}{2\pi R}=8.0\times10^{-4}$ T.""",
        r"""(a) Nửa vòng tròn ($\theta=\pi$): $\dfrac{\mu_0 i}{4R}=\dfrac{4\pi\times10^{-7}\times10}{4\times0{,}0050}=6{,}28\times10^{-4}$ T. Mỗi đoạn thẳng là một dây **bán vô hạn** kết thúc ngang với $a$, ở khoảng cách $R$: bằng một nửa dây vô hạn, mỗi đoạn $\dfrac{\mu_0 i}{4\pi R}$, nên cả hai cho $\dfrac{\mu_0 i}{2\pi R}=\dfrac{2\times10^{-7}\times10}{0{,}0050}=4{,}0\times10^{-4}$ T. Quy tắc bàn tay phải cho cùng một chiều với cả ba phần (dòng điện đi ra theo một nhánh và quay về theo nhánh kia), nên $B_a=6{,}28\times10^{-4}+4{,}0\times10^{-4}=1{,}03\times10^{-3}$ T.

(b) Xa chỗ uốn: hai dây vô hạn có dòng ngược chiều, mỗi dây cách $R$, từ trường cùng chiều: $B_b=2\times\dfrac{\mu_0 i}{2\pi R}=8{,}0\times10^{-4}$ T.""",
        chk=["rel(MU0*10/(4*0.005) + MU0*10/(2*pi*0.005), 1.03e-3, 1e-2)", "rel(2*MU0*10/(2*pi*0.005), 8.0e-4, 1e-2)"])]),

S(31, ("Example 3: field on the axis of a circular loop", "Ví dụ 3: từ trường trên trục của vòng dây tròn"),
  r"""The loop (radius $R$, current $I$) lies in the $xy$-plane; $P$ is on the $z$-axis at height $z$. Every element is perpendicular to its $\hat r$ and at the same distance $r=\sqrt{R^2+z^2}$, so $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,dl}{R^2+z^2}$ for all elements. But $d\vec B$ is perpendicular to $\hat r$, so it is tilted by the angle $\theta$ from the axis (figure). The perpendicular parts $dB_\perp$ of two opposite elements cancel; only $dB_z=dB\cos\theta$ survives, with $\cos\theta=R/\sqrt{R^2+z^2}$. With $\oint dl=2\pi R$:
$$B=\frac{\mu_0 I}{4\pi}\frac{R}{(R^2+z^2)^{3/2}}\,2\pi R=\frac{\mu_0 I R^2}{2(R^2+z^2)^{3/2}},$$
along the axis, in the sense given by the right-hand rule (counterclockwise current seen from $+z$ gives $+\hat k$). For a flat coil of $N$ turns multiply by $N$.

Limiting cases:
- centre, $z=0$: $B=\mu_0I/2R$, the same as the full circle of slide 30 (a good consistency check);
- far away, $z\gg R$: $B\approx\dfrac{\mu_0IR^2}{2z^3}=\dfrac{\mu_0\mu}{2\pi z^3}$, where $\mu=I\pi R^2$ is the **magnetic dipole moment** of the loop (Chapter 5). The slide's $\mu$ in case (2) is this dipole moment, not $\mu_0$. The loop is a magnetic dipole, and its axial field falls as $1/z^3$, exactly like the electric dipole.""",
  r"""Vòng dây (bán kính $R$, dòng điện $I$) nằm trong mặt phẳng $xy$; $P$ trên trục $z$ ở độ cao $z$. Mọi phần tử đều vuông góc với $\hat r$ của nó và cách $P$ cùng khoảng $r=\sqrt{R^2+z^2}$, nên $dB=\dfrac{\mu_0}{4\pi}\dfrac{I\,dl}{R^2+z^2}$ với mọi phần tử. Nhưng $d\vec B$ vuông góc với $\hat r$, nên nó nghiêng góc $\theta$ so với trục (hình vẽ). Các thành phần vuông góc $dB_\perp$ của hai phần tử đối diện triệt tiêu nhau; chỉ còn $dB_z=dB\cos\theta$, với $\cos\theta=R/\sqrt{R^2+z^2}$. Với $\oint dl=2\pi R$:
$$B=\frac{\mu_0 I}{4\pi}\frac{R}{(R^2+z^2)^{3/2}}\,2\pi R=\frac{\mu_0 I R^2}{2(R^2+z^2)^{3/2}},$$
hướng dọc theo trục, theo chiều cho bởi quy tắc bàn tay phải (dòng ngược chiều kim đồng hồ nhìn từ $+z$ cho $+\hat k$). Với cuộn dây phẳng $N$ vòng thì nhân với $N$.

Các trường hợp giới hạn:
- tại tâm, $z=0$: $B=\mu_0I/2R$, giống cả vòng tròn ở slide 30 (một phép kiểm tra nhất quán tốt);
- ở xa, $z\gg R$: $B\approx\dfrac{\mu_0IR^2}{2z^3}=\dfrac{\mu_0\mu}{2\pi z^3}$, trong đó $\mu=I\pi R^2$ là **mômen lưỡng cực từ** của vòng dây (Chương 5). Ký hiệu $\mu$ trong trường hợp (2) trên slide là mômen lưỡng cực này, không phải $\mu_0$. Vòng dây là một lưỡng cực từ, và từ trường trên trục giảm theo $1/z^3$, đúng như lưỡng cực điện.""", 3,
  why=(r"""Coil-on-axis questions (centre field, field at a distance, two coaxial loops, Helmholtz coils) are standard, and the far-field limit links this chapter to the magnetic dipole moment of Chapter 5.""",
       r"""Các câu hỏi về cuộn dây trên trục (từ trường tại tâm, tại một khoảng cách, hai vòng đồng trục, cuộn Helmholtz) là dạng chuẩn, và giới hạn ở xa nối chương này với mômen lưỡng cực từ của Chương 5."""),
  ex=[E(r"""A flat coil of $N=50$ turns, radius $R=10$ cm, carries $I=2.0$ A. Find $B$ (a) at its centre, (b) on the axis $10$ cm from the centre.""",
        r"""Một cuộn dây phẳng $N=50$ vòng, bán kính $R=10$ cm, mang dòng $I=2{,}0$ A. Tìm $B$ (a) tại tâm, (b) trên trục, cách tâm $10$ cm.""",
        r"""(a) $6.28\times10^{-4}$ T; (b) $2.22\times10^{-4}$ T""",
        r"""(a) $B=\dfrac{\mu_0NI}{2R}=\dfrac{4\pi\times10^{-7}\times50\times2.0}{2\times0.10}=6.28\times10^{-4}$ T.

(b) $z=R$: $B=\dfrac{\mu_0NIR^2}{2(R^2+z^2)^{3/2}}=\dfrac{\mu_0NIR^2}{2(2R^2)^{3/2}}=\dfrac{B_{\text{centre}}}{2^{3/2}}=\dfrac{6.28\times10^{-4}}{2.83}=2.22\times10^{-4}$ T.""",
        r"""(a) $B=\dfrac{\mu_0NI}{2R}=\dfrac{4\pi\times10^{-7}\times50\times2{,}0}{2\times0{,}10}=6{,}28\times10^{-4}$ T.

(b) $z=R$: $B=\dfrac{\mu_0NIR^2}{2(R^2+z^2)^{3/2}}=\dfrac{\mu_0NIR^2}{2(2R^2)^{3/2}}=\dfrac{B_{\text{tâm}}}{2^{3/2}}=\dfrac{6{,}28\times10^{-4}}{2{,}83}=2{,}22\times10^{-4}$ T.""",
        chk=["rel(MU0*50*2.0/(2*0.10), 6.28e-4, 1e-2)", "rel(MU0*50*2.0*0.10**2/(2*(0.10**2 + 0.10**2)**1.5), 2.22e-4, 1e-2)"]),
      E(r"""For the same coil, compute the exact axial field at $z=50$ cm and the dipole approximation $\mu_0\mu/2\pi z^3$. By how many percent does the approximation overestimate?""",
        r"""Với cùng cuộn dây đó, tính từ trường chính xác trên trục tại $z=50$ cm và giá trị gần đúng lưỡng cực $\mu_0\mu/2\pi z^3$. Phép gần đúng cho giá trị lớn hơn bao nhiêu phần trăm?""",
        (r"""exact $4.74\ \mu\text{T}$, dipole $5.03\ \mu\text{T}$, about $6\%$ too high""", r"""chính xác $4{,}74\ \mu\text{T}$, lưỡng cực $5{,}03\ \mu\text{T}$, lớn hơn khoảng $6\%$"""),
        r"""Exact: $B=\dfrac{4\pi\times10^{-7}\times50\times2.0\times0.010}{2(0.010+0.25)^{3/2}}=\dfrac{1.257\times10^{-6}}{0.2651}=4.74\times10^{-6}$ T.

Dipole: $\mu=NI\pi R^2=50\times2.0\times\pi\times0.010=3.14\ \text{A}\cdot\text{m}^2$, $B\approx\dfrac{\mu_0\mu}{2\pi z^3}=\dfrac{2\times10^{-7}\times3.14}{0.125}=5.03\times10^{-6}$ T. Ratio $1.06$: at $z=5R$ the dipole formula is already within $6\%$.""",
        r"""Chính xác: $B=\dfrac{4\pi\times10^{-7}\times50\times2{,}0\times0{,}010}{2(0{,}010+0{,}25)^{3/2}}=\dfrac{1{,}257\times10^{-6}}{0{,}2651}=4{,}74\times10^{-6}$ T.

Lưỡng cực: $\mu=NI\pi R^2=50\times2{,}0\times\pi\times0{,}010=3{,}14\ \text{A}\cdot\text{m}^2$, $B\approx\dfrac{\mu_0\mu}{2\pi z^3}=\dfrac{2\times10^{-7}\times3{,}14}{0{,}125}=5{,}03\times10^{-6}$ T. Tỉ số $1{,}06$: tại $z=5R$ công thức lưỡng cực đã sai lệch dưới $6\%$.""",
        chk=["rel(MU0*50*2.0*0.01/(2*(0.01 + 0.25)**1.5), 4.74e-6, 1e-2)", "rel(MU0*(50*2.0*pi*0.01)/(2*pi*0.5**3), 5.03e-6, 1e-2)",
             "rel((MU0*(50*2.0*pi*0.01)/(2*pi*0.5**3))/(MU0*50*2.0*0.01/(2*(0.01 + 0.25)**1.5)), 1.06, 1e-2)"]),
      E(r"""A wire of fixed length carrying current $i$ is bent (a) into one circular turn, (b) into a coil of two turns, each of half the radius. Find the ratios $B_b/B_a$ of the fields at the centres and $\mu_b/\mu_a$ of the dipole moments. (cf. Halliday ch. 29, problem 58)""",
        r"""Một sợi dây có chiều dài cố định mang dòng $i$ được uốn (a) thành một vòng tròn, (b) thành cuộn hai vòng, mỗi vòng có bán kính bằng một nửa. Tìm tỉ số $B_b/B_a$ của từ trường tại tâm và tỉ số $\mu_b/\mu_a$ của mômen lưỡng cực. (tham khảo Halliday ch. 29, bài 58)""",
        r"""$B_b/B_a=4$, $\mu_b/\mu_a=1/2$""",
        r"""(a) $B_a=\dfrac{\mu_0i}{2R}$, $\mu_a=i\pi R^2$. (b) $N=2$, radius $R/2$: $B_b=\dfrac{2\mu_0 i}{2(R/2)}=4\cdot\dfrac{\mu_0 i}{2R}$, $\mu_b=2i\pi(R/2)^2=\tfrac12 i\pi R^2$. More turns concentrate the field at the centre, but the area shrinks faster than the number of turns grows.""",
        r"""(a) $B_a=\dfrac{\mu_0i}{2R}$, $\mu_a=i\pi R^2$. (b) $N=2$, bán kính $R/2$: $B_b=\dfrac{2\mu_0 i}{2(R/2)}=4\cdot\dfrac{\mu_0 i}{2R}$, $\mu_b=2i\pi(R/2)^2=\tfrac12 i\pi R^2$. Nhiều vòng hơn làm từ trường tại tâm tập trung hơn, nhưng diện tích giảm nhanh hơn số vòng tăng.""",
        chk=["same((2/(Rational(1, 2)))/1, 4)", "same(2*Rational(1, 2)**2, Rational(1, 2))"])]),

S(32, ("Gauss' law for magnetism", "Định luật Gauss cho từ trường"),
  r"""Compare the two flux laws. For $\vec E$ (Chapter 3): $\Phi_E=\oint\vec E\cdot d\vec A=\dfrac{1}{\varepsilon_0}\sum q_{in}$, because electric field lines start on positive charges and end on negative charges. For $\vec B$:
$$\Phi_B=\oint\vec B\cdot d\vec A=0\quad\text{for every closed surface.}$$
Magnetic field lines have no beginning and no end: they close on themselves (circles around a wire, lines through a loop, lines that continue inside a bar magnet from S to N). The physical reason: **there is no magnetic monopole**, no isolated N or S "charge"; cut a magnet in two and you get two smaller magnets, each with N and S. Practical use: for any closed surface, the flux going in equals the flux going out, so the flux through one face can be found from the others. Unit of flux: weber, $1\ \text{Wb}=1\ \text{T}\cdot\text{m}^2$. (The slide writes $\vec E\,d\vec A$; read it as the dot product $\vec E\cdot d\vec A$ with the outward normal.)""",
  r"""So sánh hai định luật thông lượng. Với $\vec E$ (Chương 3): $\Phi_E=\oint\vec E\cdot d\vec A=\dfrac{1}{\varepsilon_0}\sum q_{in}$, vì đường sức điện bắt đầu ở điện tích dương và kết thúc ở điện tích âm. Với $\vec B$:
$$\Phi_B=\oint\vec B\cdot d\vec A=0\quad(\text{closed surface}).$$
Đường sức từ không có điểm đầu và điểm cuối: chúng tự khép kín (đường tròn quanh dây dẫn, đường đi qua vòng dây, đường tiếp tục bên trong nam châm thẳng từ S sang N). Lý do vật lý: **không tồn tại đơn cực từ**, không có "điện tích" N hay S riêng lẻ; cắt đôi một nam châm ta được hai nam châm nhỏ hơn, mỗi cái đều có N và S. Ứng dụng thực tế: với mọi mặt kín, từ thông đi vào bằng từ thông đi ra, nên có thể tìm từ thông qua một mặt từ các mặt còn lại. Đơn vị từ thông: weber, $1\ \text{Wb}=1\ \text{T}\cdot\text{m}^2$. (Slide viết $\vec E\,d\vec A$; hãy đọc là tích vô hướng $\vec E\cdot d\vec A$ với pháp tuyến hướng ra ngoài.)""", 3,
  why=(r"""This is one of Maxwell's four equations; in exams it appears as "find the flux through the missing face" and as the conceptual statement that magnetic field lines are closed.""",
       r"""Đây là một trong bốn phương trình Maxwell; trong đề thi nó xuất hiện dưới dạng "tìm từ thông qua mặt còn lại" và dưới dạng phát biểu khái niệm rằng đường sức từ là đường khép kín."""),
  ex=[E(r"""A closed surface has a flat circular top of radius $3.0$ cm, through which a uniform field $B=0.20$ T passes perpendicularly **outward**. Through the flat bottom face a flux of $0.40$ mWb passes **outward**. Find the magnitude and direction (in or out) of the flux through the curved side. (cf. Halliday ch. 32, problem 2, numbers changed)""",
        r"""Một mặt kín có mặt trên phẳng hình tròn bán kính $3{,}0$ cm, qua đó một từ trường đều $B=0{,}20$ T đi vuông góc **ra ngoài**. Qua mặt đáy phẳng có từ thông $0{,}40$ mWb đi **ra ngoài**. Tìm độ lớn và chiều (vào hay ra) của từ thông qua mặt cong bên. (tham khảo Halliday ch. 32, bài 2, đã đổi số)""",
        (r"""$0.97$ mWb, inward""", r"""$0{,}97$ mWb, đi vào"""),
        r"""Top: $\Phi_{top}=BA=0.20\times\pi(0.030)^2=5.65\times10^{-4}$ Wb (out, positive). Bottom: $+4.0\times10^{-4}$ Wb. Gauss: $\Phi_{top}+\Phi_{bottom}+\Phi_{side}=0$, so $\Phi_{side}=-(5.65+4.00)\times10^{-4}=-9.65\times10^{-4}$ Wb: about $0.97$ mWb **inward**.""",
        r"""Mặt trên: $\Phi_{trên}=BA=0{,}20\times\pi(0{,}030)^2=5{,}65\times10^{-4}$ Wb (ra, dương). Mặt đáy: $+4{,}0\times10^{-4}$ Wb. Định luật Gauss: $\Phi_{trên}+\Phi_{đáy}+\Phi_{bên}=0$, nên $\Phi_{bên}=-(5{,}65+4{,}00)\times10^{-4}=-9{,}65\times10^{-4}$ Wb: khoảng $0{,}97$ mWb **đi vào**.""",
        chk="rel(0.20*pi*0.03**2 + 0.40e-3, 0.965e-3, 1e-2)")]),

S(33, ("Ampère's law: the compass experiment", "Định luật Ampère: thí nghiệm với kim la bàn"),
  r"""A vertical wire passes through a horizontal card with small compasses placed on a circle. Left: $I=0$, all needles point the same way (Earth's field, uniform here). For a uniform field the line integral around any closed loop is zero, $\oint_C\vec B\cdot d\vec s=0$, because what you gain on one side you lose on the other. Right: with a strong current, the needles turn **tangent to the circle**: now $\vec B\parallel d\vec s$ all the way round, and the line integral is no longer zero.

The question on the slide, $\oint\vec B\cdot d\vec s=?$, is answered with the wire result: $B\cdot2\pi r=\dfrac{\mu_0 i}{2\pi r}\,2\pi r=\mu_0 i$. The radius has disappeared: the circulation depends only on the current through the loop. That is **Ampère's law**, $\oint\vec B\cdot d\vec s=\mu_0 i_{enc}$. (Small typo in the caption: "the wire carries a strong **current**".)""",
  r"""Một dây thẳng đứng xuyên qua một tấm bìa nằm ngang có đặt các la bàn nhỏ trên một đường tròn. Bên trái: $I=0$, mọi kim chỉ cùng một hướng (từ trường Trái Đất, ở đây là đều). Với từ trường đều, tích phân đường dọc theo mọi đường cong kín bằng không, $\oint_C\vec B\cdot d\vec s=0$, vì phần được ở một bên bị mất ở bên kia. Bên phải: khi có dòng điện mạnh, các kim quay **tiếp tuyến với đường tròn**: lúc này $\vec B\parallel d\vec s$ suốt một vòng, và tích phân đường không còn bằng không.

Câu hỏi trên slide, $\oint\vec B\cdot d\vec s=?$, được trả lời bằng kết quả của dây thẳng: $B\cdot2\pi r=\dfrac{\mu_0 i}{2\pi r}\,2\pi r=\mu_0 i$. Bán kính đã biến mất: lưu số chỉ phụ thuộc vào dòng điện xuyên qua đường cong. Đó là **định luật Ampère**, $\oint\vec B\cdot d\vec s=\mu_0 i_{enc}$. (Lỗi đánh máy nhỏ trong chú thích: "the wire carries a strong **current**".)""", 2),

S(34, ("Ampère's law and its sign rule", "Định luật Ampère và quy tắc dấu"),
  r"""General statement: for any closed path $C$,
$$\oint_C\vec B\cdot d\vec s=\mu_0\sum_{\text{enclosed}} i_k=\mu_0\, i_{enc}.$$
Only currents that **pierce the surface bounded by $C$** appear on the right. **Sign rule** (the hand in the figure): curl the right-hand fingers along the direction of integration; a current along the thumb counts $+$, a current against it counts $-$. In the figure $i_1$ is along the thumb and $i_2$ is opposite, so $\oint\vec B\cdot d\vec s=\mu_0(i_1-i_2)$.

Two warnings. (1) Currents outside the loop do contribute to $\vec B$ on the path; their contributions to the **integral** add up to zero. $\vec B$ in the integral is always the total field. (2) The law holds for steady currents; it is always true, but it only gives $B$ when symmetry lets us take $B$ out of the integral (next slide). The slide writes $\vec B\,d\vec s$: it is the dot product $\vec B\cdot d\vec s$.""",
  r"""Phát biểu tổng quát: với mọi đường cong kín $C$,
$$\oint_C\vec B\cdot d\vec s=\mu_0\sum_{\text{bao}} i_k=\mu_0\, i_{enc}.$$
Chỉ những dòng điện **xuyên qua mặt giới hạn bởi $C$** mới xuất hiện ở vế phải. **Quy tắc dấu** (bàn tay trong hình): khum các ngón tay phải theo chiều lấy tích phân; dòng điện cùng chiều ngón cái tính $+$, ngược chiều tính $-$. Trong hình $i_1$ cùng chiều ngón cái và $i_2$ ngược chiều, nên $\oint\vec B\cdot d\vec s=\mu_0(i_1-i_2)$.

Hai cảnh báo. (1) Dòng điện bên ngoài đường cong vẫn góp phần vào $\vec B$ trên đường cong; nhưng tổng đóng góp của chúng vào **tích phân** bằng không. $\vec B$ trong tích phân luôn là từ trường tổng. (2) Định luật đúng cho dòng điện không đổi; nó luôn đúng, nhưng chỉ cho ta tìm được $B$ khi tính đối xứng cho phép đưa $B$ ra ngoài tích phân (slide sau). Slide viết $\vec B\,d\vec s$: đó là tích vô hướng $\vec B\cdot d\vec s$.""", 3,
  why=(r"""Signed enclosed current is a frequent short exam question ("find $\oint\vec B\cdot d\vec s$ around each path"); the mistakes are forgetting the sign and counting currents outside the loop.""",
       r"""Dòng điện bao có dấu là câu hỏi ngắn thường gặp trong đề thi ("tìm $\oint\vec B\cdot d\vec s$ dọc theo mỗi đường"); lỗi thường gặp là quên dấu và tính cả dòng điện nằm ngoài đường cong."""),
  ex=[E(r"""Three long wires are perpendicular to the page: $i_1=5.0$ A out of the page and $i_2=3.0$ A into the page are inside a closed path $C$; $i_3=4.0$ A out of the page is outside $C$. Find $\oint_C\vec B\cdot d\vec s$ when $C$ is traversed (a) counterclockwise, (b) clockwise, as seen on the page.""",
        r"""Ba dây dài vuông góc với trang giấy: $i_1=5{,}0$ A hướng ra khỏi trang và $i_2=3{,}0$ A hướng vào trang nằm bên trong đường cong kín $C$; $i_3=4{,}0$ A hướng ra khỏi trang nằm ngoài $C$. Tìm $\oint_C\vec B\cdot d\vec s$ khi đi dọc $C$ (a) ngược chiều kim đồng hồ, (b) cùng chiều kim đồng hồ, nhìn trên trang giấy.""",
        r"""(a) $+2.5\times10^{-6}\ \text{T}\cdot\text{m}$; (b) $-2.5\times10^{-6}\ \text{T}\cdot\text{m}$""",
        r"""(a) Counterclockwise: the thumb points out of the page, so $i_1$ counts $+$ and $i_2$ counts $-$; $i_3$ is outside and does not count. $\oint\vec B\cdot d\vec s=\mu_0(5.0-3.0)=4\pi\times10^{-7}\times2.0=2.5\times10^{-6}\ \text{T}\cdot\text{m}$.

(b) Reversing the direction of travel reverses every sign: $-2.5\times10^{-6}\ \text{T}\cdot\text{m}$.""",
        r"""(a) Ngược chiều kim đồng hồ: ngón cái chỉ ra khỏi trang, nên $i_1$ tính $+$ và $i_2$ tính $-$; $i_3$ ở ngoài nên không tính. $\oint\vec B\cdot d\vec s=\mu_0(5{,}0-3{,}0)=4\pi\times10^{-7}\times2{,}0=2{,}5\times10^{-6}\ \text{T}\cdot\text{m}$.

(b) Đổi chiều đi thì mọi dấu đều đổi: $-2{,}5\times10^{-6}\ \text{T}\cdot\text{m}$.""",
        chk="rel(MU0*(5.0 - 3.0), 2.5e-6, 1e-2)")]),

S(35, ("When and how to apply Ampère's law", "Khi nào và cách áp dụng định luật Ampère"),
  r"""Ampère's law is always true, but it **gives $B$** only for highly symmetric current distributions: cylindrical symmetry (long straight wire, thick wire, coaxial cable, long solenoid) and circular symmetry (toroid). The slide groups the solenoid with "toroidal or circular symmetry"; strictly, a long solenoid has symmetry along its axis, which is why we will use a rectangular path for it, and a circle only for the toroid.

Method:
- **Step 1:** choose the Amperian loop through the point of interest so that on each part of it $B$ is constant in magnitude and $\vec B$ is either parallel to $d\vec s$ (then $\vec B\cdot d\vec s=B\,ds$) or perpendicular (then $0$), or $B=0$.
- **Step 2:** write $\oint\vec B\cdot d\vec s=B\times(\text{length of the parallel parts})$ and count $i_{enc}$ with signs; for a current spread over a cross-section, take only the part inside the loop.
- **Step 3:** solve for $B$, then give its direction with the right-hand rule.""",
  r"""Định luật Ampère luôn đúng, nhưng nó chỉ **cho ra $B$** với các phân bố dòng điện có tính đối xứng cao: đối xứng trụ (dây thẳng dài, dây dày, cáp đồng trục, ống dây dài) và đối xứng tròn (toroid). Slide xếp ống dây vào nhóm "đối xứng hình xuyến hoặc tròn"; nói chặt chẽ, ống dây dài có đối xứng dọc theo trục của nó, vì thế ta sẽ dùng đường cong hình chữ nhật cho nó, và chỉ dùng đường tròn cho toroid.

Phương pháp:
- **Bước 1:** chọn đường cong Ampère đi qua điểm cần tính sao cho trên từng phần của nó $B$ có độ lớn không đổi và $\vec B$ hoặc song song với $d\vec s$ (khi đó $\vec B\cdot d\vec s=B\,ds$) hoặc vuông góc (khi đó bằng $0$), hoặc $B=0$.
- **Bước 2:** viết $\oint\vec B\cdot d\vec s=B\,L_\parallel$ ($L_\parallel$: tổng độ dài các phần song song với $\vec B$) và tính $i_{enc}$ có dấu; với dòng điện phân bố trên tiết diện, chỉ lấy phần nằm trong đường cong.
- **Bước 3:** giải ra $B$, rồi xác định chiều bằng quy tắc bàn tay phải.""", 3,
  why=(r"""This three-step recipe is the same one used for Gauss' law in Chapter 3; examiners reward a correctly drawn Amperian loop and a correctly counted enclosed current even if the arithmetic slips.""",
       r"""Công thức ba bước này giống hệt cách dùng định luật Gauss ở Chương 3; người chấm cho điểm khi bạn vẽ đúng đường cong Ampère và tính đúng dòng điện bao, kể cả khi tính toán bị sai."""),
  ex=[E(r"""Can Ampère's law be used to find $B$ (a) at the centre of a single circular loop, (b) near a short straight segment of wire? Explain.""",
        r"""Có thể dùng định luật Ampère để tìm $B$ (a) tại tâm của một vòng dây tròn đơn, (b) gần một đoạn dây thẳng ngắn không? Giải thích.""",
        (r"""No in both cases: the law holds, but no path has constant $B$ parallel to $d\vec s$; use Biot–Savart.""", r"""Không, trong cả hai trường hợp: định luật vẫn đúng, nhưng không có đường cong nào trên đó $B$ không đổi và song song với $d\vec s$; hãy dùng Biot–Savart."""),
        r"""The law is true for any closed path, but to extract $B$ we need a path on which $B$ is constant and parallel (or perpendicular) to $d\vec s$. (a) Around one loop the field changes in magnitude and direction from point to point: no such path. (b) A short segment is not even a closed circuit, and its field is not the same at all points of a circle around it (it depends on the position along the segment). In both cases use the Biot–Savart law (slides 29–31).""",
        r"""Định luật đúng với mọi đường cong kín, nhưng để rút ra $B$ ta cần một đường cong trên đó $B$ không đổi và song song (hoặc vuông góc) với $d\vec s$. (a) Quanh một vòng dây, từ trường thay đổi cả độ lớn lẫn chiều từ điểm này sang điểm khác: không có đường cong như vậy. (b) Một đoạn ngắn thậm chí không phải là mạch kín, và từ trường của nó không như nhau tại mọi điểm của một đường tròn quanh nó (nó phụ thuộc vào vị trí dọc theo đoạn dây). Trong cả hai trường hợp hãy dùng định luật Biot–Savart (slide 29–31).""")]),

S(36, ("Application 1: the long straight wire (set-up)", "Ứng dụng 1: dây thẳng dài (thiết lập)"),
  r"""Set-up of the first application. By symmetry the field of a long straight wire is tangent to circles around the wire and has the same magnitude at the same distance $r$. So the Amperian loop is a **circle of radius $r$** centred on the wire, traversed in the sense of the curled fingers when the thumb follows $I$. Ask the class to finish the calculation before the next slide.""",
  r"""Thiết lập ứng dụng đầu tiên. Do đối xứng, từ trường của dây thẳng dài tiếp tuyến với các đường tròn quanh dây và có cùng độ lớn tại cùng khoảng cách $r$. Vì vậy đường cong Ampère là một **đường tròn bán kính $r$** có tâm trên dây, đi theo chiều các ngón tay khum khi ngón cái chỉ theo $I$. Yêu cầu cả lớp tự hoàn thành phép tính trước khi sang slide sau.""", 1),

S(37, ("Application 1: B of a long straight wire from Ampère's law", "Ứng dụng 1: B của dây thẳng dài từ định luật Ampère"),
  r"""On the circle $\vec B\parallel d\vec s$ and $B$ is constant, so $\oint\vec B\cdot d\vec s=B\oint ds=B\,2\pi r$. The enclosed current is $I$:
$$B\,2\pi r=\mu_0 I\ \Rightarrow\ B=\frac{\mu_0 I}{2\pi r},$$
the same result as the Biot–Savart integral of slide 29, in three lines. Unit note: the slide writes $\mu_0=4\pi\times10^{-7}$ [T/Am]; the correct unit is $\text{T}\cdot\text{m/A}$ (as on slide 26), since $B=\mu_0I/2\pi r$ must come out in tesla.

**Inside a thick wire** (an extension the exam likes): if the wire has radius $R$ and the current is uniform over the cross-section, a circle of radius $r\lt R$ encloses only $I_{enc}=I\,r^2/R^2$, so $B=\dfrac{\mu_0 I r}{2\pi R^2}$. $B$ grows linearly from zero at the axis to its maximum $\mu_0I/2\pi R$ at the surface, then falls as $1/r$ outside.""",
  r"""Trên đường tròn $\vec B\parallel d\vec s$ và $B$ không đổi, nên $\oint\vec B\cdot d\vec s=B\oint ds=B\,2\pi r$. Dòng điện bao là $I$:
$$B\,2\pi r=\mu_0 I\ \Rightarrow\ B=\frac{\mu_0 I}{2\pi r},$$
cùng kết quả với tích phân Biot–Savart ở slide 29, chỉ trong ba dòng. Lưu ý đơn vị: slide viết $\mu_0=4\pi\times10^{-7}$ [T/Am]; đơn vị đúng là $\text{T}\cdot\text{m/A}$ (như ở slide 26), vì $B=\mu_0I/2\pi r$ phải ra đơn vị tesla.

**Bên trong một dây dày** (phần mở rộng mà đề thi hay hỏi): nếu dây có bán kính $R$ và dòng điện phân bố đều trên tiết diện, một đường tròn bán kính $r\lt R$ chỉ bao dòng $I_{enc}=I\,r^2/R^2$, nên $B=\dfrac{\mu_0 I r}{2\pi R^2}$. $B$ tăng tuyến tính từ không tại trục đến cực đại $\mu_0I/2\pi R$ tại mặt ngoài, rồi giảm theo $1/r$ bên ngoài.""", 3,
  why=(r"""The inside/outside wire, the coaxial cable and the hollow cylinder are the standard Ampère's-law exam problems; the key is always the enclosed current.""",
       r"""Dây dẫn bên trong/bên ngoài, cáp đồng trục và hình trụ rỗng là các bài thi chuẩn về định luật Ampère; mấu chốt luôn là dòng điện bao."""),
  ex=[E(r"""A long straight wire of radius $R=2.0$ mm carries $I=10$ A uniformly over its cross-section. Find $B$ at (a) $r=0.50$ mm, (b) $r=2.0$ mm, (c) $r=5.0$ mm from the axis.""",
        r"""Một dây thẳng dài bán kính $R=2{,}0$ mm mang dòng $I=10$ A phân bố đều trên tiết diện. Tìm $B$ tại (a) $r=0{,}50$ mm, (b) $r=2{,}0$ mm, (c) $r=5{,}0$ mm tính từ trục.""",
        r"""(a) $0.25$ mT; (b) $1.0$ mT; (c) $0.40$ mT""",
        r"""(a) Inside: $I_{enc}=I r^2/R^2$, $B=\dfrac{\mu_0Ir}{2\pi R^2}=\dfrac{2\times10^{-7}\times10\times5.0\times10^{-4}}{(2.0\times10^{-3})^2}=2.5\times10^{-4}$ T.

(b) Surface: $B=\dfrac{\mu_0 I}{2\pi R}=\dfrac{2\times10^{-7}\times10}{2.0\times10^{-3}}=1.0\times10^{-3}$ T (both formulas agree here).

(c) Outside: $B=\dfrac{2\times10^{-7}\times10}{5.0\times10^{-3}}=4.0\times10^{-4}$ T.""",
        r"""(a) Bên trong: $I_{enc}=I r^2/R^2$, $B=\dfrac{\mu_0Ir}{2\pi R^2}=\dfrac{2\times10^{-7}\times10\times5{,}0\times10^{-4}}{(2{,}0\times10^{-3})^2}=2{,}5\times10^{-4}$ T.

(b) Tại mặt ngoài: $B=\dfrac{\mu_0 I}{2\pi R}=\dfrac{2\times10^{-7}\times10}{2{,}0\times10^{-3}}=1{,}0\times10^{-3}$ T (hai công thức trùng nhau ở đây).

(c) Bên ngoài: $B=\dfrac{2\times10^{-7}\times10}{5{,}0\times10^{-3}}=4{,}0\times10^{-4}$ T.""",
        chk=["rel(MU0*10*0.5e-3/(2*pi*(2e-3)**2), 2.5e-4, 1e-2)", "rel(MU0*10/(2*pi*2e-3), 1.0e-3, 1e-2)", "rel(MU0*10/(2*pi*5e-3), 4.0e-4, 1e-2)"]),
      E(r"""Two long parallel wires $10$ cm apart carry $I_1=6.0$ A and $I_2=2.0$ A in **opposite** directions. Where on the line through the two wires (in the plane perpendicular to them) is the net field zero?""",
        r"""Hai dây dài song song cách nhau $10$ cm mang dòng $I_1=6{,}0$ A và $I_2=2{,}0$ A **ngược chiều** nhau. Tại đâu trên đường thẳng đi qua hai dây (trong mặt phẳng vuông góc với chúng) từ trường tổng bằng không?""",
        (r"""$5.0$ cm beyond wire 2 (on the side away from wire 1), i.e. $15$ cm from wire 1""", r"""$5{,}0$ cm phía sau dây 2 (về phía xa dây 1), tức là cách dây 1 $15$ cm"""),
        r"""Between the wires, antiparallel currents give fields in the **same** direction, so no zero there. Outside, the fields are opposite; the zero must be nearer the smaller current. At distance $x$ beyond wire 2: $\dfrac{\mu_0I_1}{2\pi(d+x)}=\dfrac{\mu_0I_2}{2\pi x}\Rightarrow 6.0x=2.0(0.10+x)\Rightarrow x=0.050$ m. Check: $2\times10^{-7}\times6.0/0.15=8.0\ \mu\text{T}=2\times10^{-7}\times2.0/0.050$.""",
        r"""Giữa hai dây, các dòng ngược chiều cho từ trường **cùng** chiều, nên không có điểm triệt tiêu ở đó. Bên ngoài, hai từ trường ngược chiều; điểm triệt tiêu phải gần dòng nhỏ hơn. Tại khoảng cách $x$ phía sau dây 2: $\dfrac{\mu_0I_1}{2\pi(d+x)}=\dfrac{\mu_0I_2}{2\pi x}\Rightarrow 6{,}0x=2{,}0(0{,}10+x)\Rightarrow x=0{,}050$ m. Kiểm tra: $2\times10^{-7}\times6{,}0/0{,}15=8{,}0\ \mu\text{T}=2\times10^{-7}\times2{,}0/0{,}050$.""",
        chk=["same(solve(6*x - 2*(Rational(1, 10) + x), x)[0], Rational(1, 20))", "rel(2e-7*6.0/0.15, 2e-7*2.0/0.05, 1e-9)"]),
      E(r"""A coaxial cable: a solid inner conductor of radius $1.0$ mm carries $2.0$ A out of the page; a thin outer cylindrical shell of radius $4.0$ mm carries $2.0$ A back into the page. Find $B$ at (a) $r=2.0$ mm, (b) $r=6.0$ mm. (cf. Young and Freedman ch. 28, exercise 28.39)""",
        r"""Một cáp đồng trục: lõi đặc bán kính $1{,}0$ mm mang $2{,}0$ A hướng ra khỏi trang; vỏ trụ mỏng bên ngoài bán kính $4{,}0$ mm mang $2{,}0$ A quay về, hướng vào trang. Tìm $B$ tại (a) $r=2{,}0$ mm, (b) $r=6{,}0$ mm. (tham khảo Young và Freedman ch. 28, bài 28.39)""",
        (r"""(a) $2.0\times10^{-4}$ T, counterclockwise; (b) $0$""", r"""(a) $2{,}0\times10^{-4}$ T, ngược chiều kim đồng hồ; (b) $0$"""),
        r"""Circular Amperian loops centred on the axis. (a) Between the conductors $I_{enc}=2.0$ A: $B=\dfrac{2\times10^{-7}\times2.0}{2.0\times10^{-3}}=2.0\times10^{-4}$ T, counterclockwise as seen on the page (current out of the page). (b) Outside the cable $I_{enc}=2.0-2.0=0$, and by symmetry $B$ is the same all round, so $B\cdot2\pi r=0$, $B=0$. This is why coaxial cables do not disturb their surroundings.""",
        r"""Đường cong Ampère là các đường tròn có tâm trên trục. (a) Giữa hai vật dẫn $I_{enc}=2{,}0$ A: $B=\dfrac{2\times10^{-7}\times2{,}0}{2{,}0\times10^{-3}}=2{,}0\times10^{-4}$ T, ngược chiều kim đồng hồ khi nhìn trên trang (dòng điện ra khỏi trang). (b) Bên ngoài cáp $I_{enc}=2{,}0-2{,}0=0$, và do đối xứng $B$ như nhau trên cả vòng tròn, nên $B\cdot2\pi r=0$, $B=0$. Đó là lý do cáp đồng trục không gây nhiễu xung quanh.""",
        chk=["rel(2e-7*2.0/2.0e-3, 2.0e-4, 1e-2)", "same(2 - 2, 0)"])]),

S(38, ("Application 2: the solenoid", "Ứng dụng 2: ống dây (solenoid)"),
  r"""A **solenoid** is a wire wound around a cylinder in a tight helix. Look at the field lines in the figure: inside, they are crowded, straight and parallel to the axis, so the field is strong and **uniform**; outside, they spread over a huge region, so the field is weak. For a long, tightly wound solenoid we take $B\approx0$ outside (ideal solenoid). The direction inside comes from the right-hand rule of slide 25 (fingers along the current in the turns, thumb along $\vec B$). The new quantity is $n=N/L$, the **number of turns per unit length** (turns per metre). The rectangle drawn in the figure is the Amperian path for the next slide: one long side inside, the opposite side outside. Near the ends the field is weaker (about half of the central value at the very end).""",
  r"""**Ống dây (solenoid)** là một sợi dây quấn quanh một hình trụ thành đường xoắn ốc khít. Nhìn các đường sức trong hình: bên trong, chúng dày đặc, thẳng và song song với trục, nên từ trường mạnh và **đều**; bên ngoài, chúng trải ra một vùng rất rộng, nên từ trường yếu. Với ống dây dài, quấn khít, ta coi $B\approx0$ bên ngoài (ống dây lý tưởng). Chiều bên trong lấy từ quy tắc bàn tay phải ở slide 25 (các ngón tay theo dòng điện trong các vòng, ngón cái theo $\vec B$). Đại lượng mới là $n=N/L$, **số vòng trên một đơn vị chiều dài** (số vòng trên mét). Hình chữ nhật vẽ trong hình là đường cong Ampère cho slide sau: một cạnh dài ở bên trong, cạnh đối diện ở bên ngoài. Gần hai đầu từ trường yếu hơn (ngay tại đầu ống chỉ khoảng một nửa giá trị ở giữa).""", 2),

S(39, ("Application 2: B inside a long solenoid", "Ứng dụng 2: B bên trong ống dây dài"),
  r"""Take the rectangle $abcd$: side $ab$ of length $l$ inside, parallel to the axis; side $cd$ outside; sides $bc$ and $da$ crossing the windings. Contributions: on $ab$, $\vec B\parallel d\vec s$, giving $Bl$; on $cd$, $B\approx0$; on $bc$ and $da$, $\vec B\perp d\vec s$ inside and $B\approx0$ outside, giving $0$. So $\oint\vec B\cdot d\vec s=Bl$.

Enclosed current: the rectangle is crossed by the $nl$ turns that lie along length $l$, each carrying $i$, so $i_{enc}=nli$:
$$Bl=\mu_0 n l i\ \Rightarrow\ B=\mu_0 n i.$$
$B$ does not depend on the radius of the solenoid, nor on where you are inside it, nor on its total length: only the turns per metre count. Classic mistakes: using $N$ instead of $n=N/L$ (this changes the answer by a factor equal to the length in metres), and forgetting to convert turns/cm into turns/m. (Unit note again: $\mu_0$ is in $\text{T}\cdot\text{m/A}$.)""",
  r"""Lấy hình chữ nhật $abcd$: cạnh $ab$ dài $l$ ở bên trong, song song với trục; cạnh $cd$ ở bên ngoài; các cạnh $bc$ và $da$ cắt ngang các vòng dây. Các đóng góp: trên $ab$, $\vec B\parallel d\vec s$, cho $Bl$; trên $cd$, $B\approx0$; trên $bc$ và $da$, $\vec B\perp d\vec s$ ở bên trong và $B\approx0$ ở bên ngoài, cho $0$. Vậy $\oint\vec B\cdot d\vec s=Bl$.

Dòng điện bao: hình chữ nhật bị xuyên qua bởi $nl$ vòng dây nằm trên chiều dài $l$, mỗi vòng mang dòng $i$, nên $i_{enc}=nli$:
$$Bl=\mu_0 n l i\ \Rightarrow\ B=\mu_0 n i.$$
$B$ không phụ thuộc vào bán kính ống dây, không phụ thuộc vào vị trí bên trong ống, cũng không phụ thuộc vào tổng chiều dài: chỉ số vòng trên mét là quan trọng. Lỗi kinh điển: dùng $N$ thay cho $n=N/L$ (làm sai đáp số một thừa số bằng chiều dài tính bằng mét), và quên đổi vòng/cm sang vòng/m. (Nhắc lại về đơn vị: $\mu_0$ tính bằng $\text{T}\cdot\text{m/A}$.)""", 3,
  why=(r"""$B=\mu_0ni$ is used again in Chapter 7 for the flux, the induced emf and the self-inductance of a solenoid ($L=\mu_0n^2Al$), so a wrong $n$ propagates through several exam questions.""",
       r"""$B=\mu_0ni$ được dùng lại ở Chương 7 để tính từ thông, suất điện động cảm ứng và độ tự cảm của ống dây ($L=\mu_0n^2Al$), nên một giá trị $n$ sai sẽ lan qua nhiều câu hỏi trong đề thi."""),
  ex=[E(r"""A solenoid $80$ cm long has $1000$ turns and carries $2.0$ A. Find the field inside. Does the answer change if the radius of the solenoid is doubled? (cf. Halliday ch. 29, problem 50)""",
        r"""Một ống dây dài $80$ cm có $1000$ vòng và mang dòng $2{,}0$ A. Tìm từ trường bên trong. Đáp số có thay đổi không nếu bán kính ống dây tăng gấp đôi? (tham khảo Halliday ch. 29, bài 50)""",
        (r"""$B=3.1\times10^{-3}$ T; no""", r"""$B=3{,}1\times10^{-3}$ T; không"""),
        r"""$n=N/L=1000/0.80=1250$ turns/m. $B=\mu_0ni=4\pi\times10^{-7}\times1250\times2.0=3.14\times10^{-3}$ T. The radius does not appear in $B=\mu_0ni$ (as long as the solenoid stays long compared with its radius), so the field is unchanged.""",
        r"""$n=N/L=1000/0{,}80=1250$ vòng/m. $B=\mu_0ni=4\pi\times10^{-7}\times1250\times2{,}0=3{,}14\times10^{-3}$ T. Bán kính không xuất hiện trong $B=\mu_0ni$ (miễn là ống dây vẫn dài so với bán kính của nó), nên từ trường không đổi.""",
        chk="rel(MU0*(1000/0.80)*2.0, 3.14e-3, 1e-2)"),
      E(r"""A solenoid $1.00$ m long and $2.0$ cm in diameter carries $10.0$ A, and the field inside is $12.0$ mT. How many turns does it have, and what length of wire was used? (cf. Halliday ch. 29, problem 52, numbers changed)""",
        r"""Một ống dây dài $1{,}00$ m, đường kính $2{,}0$ cm, mang dòng $10{,}0$ A, và từ trường bên trong là $12{,}0$ mT. Ống dây có bao nhiêu vòng, và đã dùng bao nhiêu mét dây? (tham khảo Halliday ch. 29, bài 52, đã đổi số)""",
        (r"""$N\approx955$ turns; wire length $\approx60.0$ m""", r"""$N\approx955$ vòng; chiều dài dây $\approx60{,}0$ m"""),
        r"""$n=\dfrac{B}{\mu_0 i}=\dfrac{0.0120}{4\pi\times10^{-7}\times10.0}=955$ turns/m, so $N=nL=955$ turns. Each turn has length $\pi d=\pi\times0.020=0.0628$ m, so the wire is $955\times0.0628=60.0$ m long.""",
        r"""$n=\dfrac{B}{\mu_0 i}=\dfrac{0{,}0120}{4\pi\times10^{-7}\times10{,}0}=955$ vòng/m, nên $N=nL=955$ vòng. Mỗi vòng dài $\pi d=\pi\times0{,}020=0{,}0628$ m, nên dây dài $955\times0{,}0628=60{,}0$ m.""",
        chk=["rel(0.0120*1.00/(MU0*10.0), 955, 1e-2)", "rel(0.0120*1.00/(MU0*10.0)*pi*0.020, 60.0, 1e-2)"]),
      E(r"""Inside a long solenoid with $50$ turns/cm, an electron moves at $2.0\times10^7$ m/s perpendicular to the axis, on a circle of radius $2.0$ cm. What is the current in the solenoid? (cf. Halliday ch. 29, problem 53, numbers changed)""",
        r"""Bên trong một ống dây dài có $50$ vòng/cm, một electron chuyển động với tốc độ $2{,}0\times10^7$ m/s vuông góc với trục, trên đường tròn bán kính $2{,}0$ cm. Dòng điện trong ống dây bằng bao nhiêu? (tham khảo Halliday ch. 29, bài 53, đã đổi số)""",
        r"""$i\approx0.90$ A""",
        r"""Chapter 5: $r=\dfrac{m_ev}{eB}$, so $B=\dfrac{m_ev}{er}=\dfrac{9.11\times10^{-31}\times2.0\times10^7}{1.602\times10^{-19}\times0.020}=5.69\times10^{-3}$ T. With $n=50$ turns/cm $=5000$ turns/m: $i=\dfrac{B}{\mu_0 n}=\dfrac{5.69\times10^{-3}}{4\pi\times10^{-7}\times5000}=0.90$ A.""",
        r"""Chương 5: $r=\dfrac{m_ev}{eB}$, nên $B=\dfrac{m_ev}{er}=\dfrac{9{,}11\times10^{-31}\times2{,}0\times10^7}{1{,}602\times10^{-19}\times0{,}020}=5{,}69\times10^{-3}$ T. Với $n=50$ vòng/cm $=5000$ vòng/m: $i=\dfrac{B}{\mu_0 n}=\dfrac{5{,}69\times10^{-3}}{4\pi\times10^{-7}\times5000}=0{,}90$ A.""",
        chk=["rel(M_E*2.0e7/(E_CH*0.020), 5.69e-3, 1e-2)", "rel(M_E*2.0e7/(E_CH*0.020)/(MU0*5000), 0.90, 1e-2)"])]),

S(40, ("Application 3: the toroid", "Ứng dụng 3: cuộn dây hình xuyến (toroid)"),
  r"""A **toroid** is a solenoid bent into a doughnut: $N$ turns in total, inner radius $a$, outer radius $b$. By symmetry the field lines inside the core are circles centred on the axis of the doughnut, so the Amperian loop is a circle of radius $r$ (blue dashed line). For $a\lt r\lt b$ the circle is crossed $N$ times by the current $i$ in the same direction:
$$B\,2\pi r=\mu_0 N i\ \Rightarrow\ B=\frac{\mu_0 N i}{2\pi r}\qquad(a\lt r\lt b).$$
Points to stress: (1) the field is **not uniform**: it falls as $1/r$, stronger at the inner edge; (2) outside the windings $B=0$: for $r\lt a$ no current is enclosed, and for $r\gt b$ the circle is crossed by $Ni$ going up and $Ni$ coming down, total zero; (3) $N/2\pi r$ plays the role of $n$, so a toroid with a large radius looks locally like a solenoid. In the figure the field circulates clockwise ($\vec B$ up on the left, down on the right); reversing the current reverses it. (The slide's formula holds only for $a\lt r\lt b$, which it does not state; and again the unit of $\mu_0$ is $\text{T}\cdot\text{m/A}$.)""",
  r"""**Toroid** là một ống dây được uốn thành hình bánh vòng (hình xuyến): tổng cộng $N$ vòng, bán kính trong $a$, bán kính ngoài $b$. Do đối xứng, đường sức trong lõi là các đường tròn có tâm trên trục của hình xuyến, nên đường cong Ampère là một đường tròn bán kính $r$ (nét đứt màu xanh). Với $a\lt r\lt b$ đường tròn bị dòng điện $i$ xuyên qua $N$ lần theo cùng một chiều:
$$B\,2\pi r=\mu_0 N i\ \Rightarrow\ B=\frac{\mu_0 N i}{2\pi r}\qquad(a\lt r\lt b).$$
Những điểm cần nhấn mạnh: (1) từ trường **không đều**: nó giảm theo $1/r$, mạnh hơn ở mép trong; (2) bên ngoài các vòng dây $B=0$: với $r\lt a$ không có dòng điện nào bị bao, và với $r\gt b$ đường tròn bị xuyên qua bởi $Ni$ đi lên và $Ni$ đi xuống, tổng bằng không; (3) $N/2\pi r$ đóng vai trò của $n$, nên một toroid có bán kính lớn trông giống cục bộ một ống dây. Trong hình từ trường quay cùng chiều kim đồng hồ ($\vec B$ đi lên ở bên trái, đi xuống ở bên phải); đổi chiều dòng điện thì từ trường đổi chiều. (Công thức trên slide chỉ đúng với $a\lt r\lt b$, điều mà slide không ghi; và một lần nữa đơn vị của $\mu_0$ là $\text{T}\cdot\text{m/A}$.)""", 3,
  why=(r"""The toroid tests whether the student really counts the enclosed current (zero outside, $Ni$ inside) instead of memorising a formula; it returns in Chapter 7 for the inductance of a toroid.""",
       r"""Toroid kiểm tra xem bạn có thật sự tính dòng điện bao (bằng không bên ngoài, bằng $Ni$ bên trong) thay vì chỉ học thuộc công thức; nó xuất hiện lại ở Chương 7 khi tính độ tự cảm của toroid."""),
  ex=[E(r"""A toroid has $N=400$ turns, inner radius $a=10$ cm, outer radius $b=14$ cm, and carries $1.5$ A. Find $B$ (a) at $r=a$ (just inside the core), (b) at $r=b$, (c) at $r=20$ cm. (cf. Halliday ch. 29, problem 49, numbers changed)""",
        r"""Một toroid có $N=400$ vòng, bán kính trong $a=10$ cm, bán kính ngoài $b=14$ cm, mang dòng $1{,}5$ A. Tìm $B$ (a) tại $r=a$ (ngay bên trong lõi), (b) tại $r=b$, (c) tại $r=20$ cm. (tham khảo Halliday ch. 29, bài 49, đã đổi số)""",
        r"""(a) $1.2\times10^{-3}$ T; (b) $8.6\times10^{-4}$ T; (c) $0$""",
        r"""(a) $B=\dfrac{\mu_0Ni}{2\pi r}=\dfrac{2\times10^{-7}\times400\times1.5}{0.10}=1.2\times10^{-3}$ T.

(b) $B=\dfrac{2\times10^{-7}\times400\times1.5}{0.14}=8.6\times10^{-4}$ T: about $30\%$ weaker than at the inner edge, because $B\propto1/r$.

(c) Outside the windings the net enclosed current is $Ni-Ni=0$, so $B=0$.""",
        r"""(a) $B=\dfrac{\mu_0Ni}{2\pi r}=\dfrac{2\times10^{-7}\times400\times1{,}5}{0{,}10}=1{,}2\times10^{-3}$ T.

(b) $B=\dfrac{2\times10^{-7}\times400\times1{,}5}{0{,}14}=8{,}6\times10^{-4}$ T: yếu hơn khoảng $30\%$ so với ở mép trong, vì $B\propto1/r$.

(c) Bên ngoài các vòng dây, dòng điện bao tổng cộng là $Ni-Ni=0$, nên $B=0$.""",
        chk=["rel(MU0*400*1.5/(2*pi*0.10), 1.2e-3, 1e-2)", "rel(MU0*400*1.5/(2*pi*0.14), 8.6e-4, 1e-2)", "rel(1 - 0.10/0.14, 0.29, 2e-2)"])]),
]
