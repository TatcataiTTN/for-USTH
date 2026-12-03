# -*- coding: utf-8 -*-
"""Physics II, Lecture L02 (Part A slides 26-65 of 126): electric fields: field lines, point charges and superposition,
the dipole field, continuous distributions (line, ring, disk, sheet), charges and dipoles in a uniform field."""
from lec_lib import S, E

LECTURE = dict(id="L02", pages=40,
    title=("Electric fields: field lines, point charges, dipoles, continuous distributions, charges and dipoles in a field",
           "Điện trường: đường sức, điện tích điểm, lưỡng cực, phân bố điện tích liên tục, điện tích và lưỡng cực trong điện trường"),
    chapter="Chapter 2 · Electric fields (Part A slides 26–65 of 126) · Chương 2 · Điện trường (slide 26–65 trên 126)",
    books="Halliday ch. 22 · Young and Freedman ch. 21",
    intro=(r"""This lecture is Chapter 2 of Part A (slides 26–65 of the 126-slide Electrostatics deck by Dr. Le Minh Tien). It has five parts:

- slides 26–30: the electric field $\vec E=\vec F/q_0$ and **field lines** (uniform and non-uniform fields, patterns of two charges);
- slides 31–41: the field of a **point charge**, **superposition** for many charges (Checkpoint 2.1, Example 2.1) and the field of an **electric dipole** on its axis (the sprite example);
- slides 42–51: **continuous charge distributions**: the method $d\vec E=k\,dq\,\hat r/r^2$, a line of charge, a ring, a disk, an infinite sheet, and the dipole on its perpendicular bisector;
- slides 52–58: a **point charge in a field**: Millikan's experiment, the ink-jet printer, electrical breakdown, deflection between plates (Checkpoint 2.3, Example 2.6);
- slides 59–65: a **dipole in a uniform field**: zero net force, torque $\vec\tau=\vec p\times\vec E$, potential energy $U=-\vec p\cdot\vec E$, microwave cooking, Checkpoint 2.4 and Example 2.7.

Teaching plan: spend most of the time on superposition by components (slides 31–36) and on the symmetry argument for continuous distributions (slides 42–50), because these two skills decide most midterm problems. Then treat a charge between plates as projectile motion with $g$ replaced by $qE/m$, and finish with the torque and energy of a dipole. A few slides contain small mistakes (slides 32, 45, 56, 61 and 65); the scripts point them out.""",
           r"""Bài này là Chương 2 của Phần A (slide 26–65 trong bộ 126 slide Tĩnh điện của TS. Lê Minh Tiến). Bài gồm năm phần:

- slide 26–30: điện trường $\vec E=\vec F/q_0$ và **đường sức điện** (điện trường đều và không đều, hình ảnh đường sức của hai điện tích);
- slide 31–41: điện trường của **điện tích điểm**, **nguyên lý chồng chất** cho nhiều điện tích (Checkpoint 2.1, Ví dụ 2.1) và điện trường của **lưỡng cực điện** trên trục (ví dụ về sprite);
- slide 42–51: **phân bố điện tích liên tục**: phương pháp $d\vec E=k\,dq\,\hat r/r^2$, thanh tích điện, vòng tròn, đĩa, mặt phẳng vô hạn, và lưỡng cực trên đường trung trực;
- slide 52–58: **điện tích điểm trong điện trường**: thí nghiệm Millikan, máy in phun, sự đánh thủng điện của không khí, độ lệch giữa hai bản (Checkpoint 2.3, Ví dụ 2.6);
- slide 59–65: **lưỡng cực trong điện trường đều**: hợp lực bằng không, mômen lực $\vec\tau=\vec p\times\vec E$, thế năng $U=-\vec p\cdot\vec E$, lò vi sóng, Checkpoint 2.4 và Ví dụ 2.7.

Kế hoạch giảng: dành nhiều thời gian nhất cho chồng chất điện trường theo thành phần (slide 31–36) và cho lập luận đối xứng trong phân bố liên tục (slide 42–50), vì hai kỹ năng này quyết định phần lớn bài tập giữa kỳ. Sau đó xem điện tích giữa hai bản như chuyển động ném ngang với $g$ thay bằng $qE/m$, và kết thúc bằng mômen lực và thế năng của lưỡng cực. Một vài slide có lỗi nhỏ (slide 32, 45, 56, 61 và 65); kịch bản sẽ chỉ ra từng chỗ."""))

SLIDES = [
S(26, ("Electric field and field lines", "Điện trường và đường sức điện"),
  r"""We open Chapter 2 with the definition: the electric field at a point is the force on a small positive test charge placed there, divided by that charge, $\vec E=\vec F/q_0$, in N/C. The field belongs to the point in space, not to the test charge: doubling $q_0$ doubles $\vec F$ but leaves $\vec E$ unchanged.

Field lines are a map of $\vec E$. (1) They start on positive charges and end on negative charges. (2) The field at a point is **tangent** to the line through that point: look at $\vec E_1$ and $\vec E_2$ in the figure, each drawn along the curve at points 1 and 2. (3) The third rule, about the density of lines, comes on the next slide. Two field lines never cross, because the field has only one direction at each point.""",
  r"""Ta mở đầu Chương 2 bằng định nghĩa: điện trường tại một điểm là lực tác dụng lên một điện tích thử dương nhỏ đặt tại đó, chia cho điện tích ấy, $\vec E=\vec F/q_0$, đơn vị N/C. Điện trường là tính chất của điểm trong không gian, không phải của điện tích thử: tăng gấp đôi $q_0$ thì $\vec F$ tăng gấp đôi nhưng $\vec E$ không đổi.

Đường sức điện là bản đồ của $\vec E$. (1) Đường sức xuất phát từ điện tích dương và kết thúc ở điện tích âm. (2) Điện trường tại một điểm **tiếp tuyến** với đường sức đi qua điểm đó: xem $\vec E_1$ và $\vec E_2$ trên hình, mỗi vectơ được vẽ dọc theo đường cong tại điểm 1 và 2. (3) Quy tắc thứ ba, về mật độ đường sức, ở slide sau. Hai đường sức không bao giờ cắt nhau, vì tại mỗi điểm điện trường chỉ có một hướng.""", 3,
  why=(r"""Field-line pictures appear in almost every multiple-choice part of the midterm: direction = tangent, strength = density, lines run from $+$ to $-$.""",
       r"""Hình đường sức xuất hiện trong gần như mọi câu trắc nghiệm của đề giữa kỳ: hướng = tiếp tuyến, độ lớn = mật độ, đường sức đi từ $+$ sang $-$.""")),

S(27, ("Density of field lines measures the field strength", "Mật độ đường sức đo độ lớn điện trường"),
  r"""Same slide with rule 3 highlighted and the symbols explained: $q_0$ is a **small positive** test charge (small, so that it does not push the source charges away), $\vec F$ the electrostatic force on it. Rule 3: the magnitude of $\vec E$ is proportional to the number of lines per unit area of a surface **perpendicular** to the lines, $E\sim\Delta N/\Delta A_\perp$.

Point at the figure: the tilted sheet of area $A$ is crossed by exactly the same lines as its projection $A'=A\cos\theta$ perpendicular to the field. So we must count lines per perpendicular area, not per tilted area. Where lines crowd together (near a charge) the field is strong; where they spread out, it is weak. This idea of "lines through an area" becomes the electric flux in Chapter 3.""",
  r"""Cùng slide nhưng làm nổi quy tắc 3 và giải thích ký hiệu: $q_0$ là điện tích thử **dương và nhỏ** (nhỏ để không đẩy các điện tích nguồn đi chỗ khác), $\vec F$ là lực tĩnh điện tác dụng lên nó. Quy tắc 3: độ lớn của $\vec E$ tỉ lệ với số đường sức đi qua một đơn vị diện tích của mặt **vuông góc** với đường sức, $E\sim\Delta N/\Delta A_\perp$.

Chỉ vào hình: tấm nghiêng diện tích $A$ bị cắt bởi đúng những đường sức cắt hình chiếu $A'=A\cos\theta$ của nó lên mặt vuông góc với điện trường. Vì vậy phải đếm số đường sức trên diện tích vuông góc, không phải trên diện tích nghiêng. Nơi đường sức dày (gần điện tích) điện trường mạnh; nơi đường sức thưa, điện trường yếu. Ý tưởng "số đường sức qua một diện tích" sẽ trở thành thông lượng điện ở Chương 3.""", 2),

S(28, ("Uniform electric field", "Điện trường đều"),
  r"""A **uniform** field has the same magnitude and direction at every point: its lines are straight, parallel and equally spaced. Left: a large flat sheet of positive charge; lines leave both faces at right angles. Right: two parallel plates carrying $+q$ and $-q$ (edge view): between the plates the lines are straight and equally spaced, so $\vec E$ is uniform and points from the $+$ plate to the $-$ plate; only near the edges do the lines bulge outward (fringing). This is the field used later for Millikan's chamber and for the ink-jet deflecting plates.""",
  r"""Điện trường **đều** có cùng độ lớn và cùng hướng tại mọi điểm: đường sức là những đường thẳng song song, cách đều nhau. Bên trái: một tấm phẳng rộng tích điện dương; đường sức rời cả hai mặt theo phương vuông góc. Bên phải: hai bản song song mang $+q$ và $-q$ (nhìn từ cạnh): giữa hai bản đường sức thẳng và cách đều, nên $\vec E$ đều và hướng từ bản $+$ sang bản $-$; chỉ gần mép bản đường sức mới cong ra ngoài (hiệu ứng bờ). Đây là điện trường dùng sau này cho buồng Millikan và cho hai bản làm lệch của máy in phun.""", 2),

S(29, ("Field lines of two equal charges", "Đường sức của hai điện tích bằng nhau"),
  r"""A **non-uniform** field changes from point to point. Left: two equal positive charges. No line joins them; the lines bend away from each other. At the midpoint $O$ the two fields are equal and opposite, so $\vec E=0$ there (no lines pass through $O$). At $P$ on the perpendicular bisector, the vertical components cancel and the net field points along the bisector, away from the pair.

Right: equal and opposite charges, an **electric dipole**. Lines leave $+$ and end on $-$. At $P$ on the bisector the horizontal components cancel and $\vec E_P$ has only a vertical component, pointing from the $+$ side toward the $-$ side (downward here). The orange arrow on the left of each figure shows the same rule: $\vec E$ is tangent to the line.""",
  r"""Điện trường **không đều** thay đổi từ điểm này sang điểm khác. Bên trái: hai điện tích dương bằng nhau. Không có đường sức nào nối chúng; các đường sức uốn cong tránh xa nhau. Tại trung điểm $O$ hai điện trường bằng nhau và ngược chiều nên $\vec E=0$ (không có đường sức đi qua $O$). Tại $P$ trên đường trung trực, các thành phần thẳng đứng triệt tiêu và điện trường tổng hướng dọc theo trung trực, ra xa hai điện tích.

Bên phải: hai điện tích bằng nhau và trái dấu, tức **lưỡng cực điện**. Đường sức rời $+$ và kết thúc ở $-$. Tại $P$ trên trung trực các thành phần nằm ngang triệt tiêu, $\vec E_P$ chỉ còn thành phần thẳng đứng, hướng từ phía $+$ sang phía $-$ (ở đây là hướng xuống). Mũi tên màu cam bên trái mỗi hình minh họa cùng quy tắc: $\vec E$ tiếp tuyến với đường sức.""", 2,
  ex=[E(r"""Two positive charges, $q_1=+4.0\ \mu\text{C}$ at $x=0$ and $q_2=+1.0\ \mu\text{C}$ at $x=0.30$ m, are on the $x$ axis. Where on the axis (other than infinity) is the net field zero?""",
        r"""Hai điện tích dương $q_1=+4.0\ \mu\text{C}$ tại $x=0$ và $q_2=+1.0\ \mu\text{C}$ tại $x=0.30$ m nằm trên trục $x$. Tại điểm nào trên trục (ngoài vô cực) điện trường tổng bằng không?""",
        r"""$x=0.20$ m""",
        r"""Same signs: the fields can cancel only **between** the charges, where they point in opposite directions. At $x$ between them: $k\frac{4.0}{x^2}=k\frac{1.0}{(0.30-x)^2}$. Take square roots: $\frac{2}{x}=\frac{1}{0.30-x}$, so $0.60-2x=x$ and $x=0.20$ m, closer to the smaller charge. Check: $kq_1/0.20^2=kq_2/0.10^2$.""",
        r"""Cùng dấu: các điện trường chỉ có thể triệt tiêu **giữa** hai điện tích, nơi chúng ngược chiều. Tại $x$ nằm giữa: $k\frac{4.0}{x^2}=k\frac{1.0}{(0.30-x)^2}$. Lấy căn: $\frac{2}{x}=\frac{1}{0.30-x}$, nên $0.60-2x=x$ và $x=0.20$ m, gần điện tích nhỏ hơn. Kiểm tra: $kq_1/0.20^2=kq_2/0.10^2$.""",
        chk=["rel(0.30*2/3, 0.20, 1e-9)", "rel(K_E*4e-6/0.20**2, K_E*1e-6/0.10**2, 1e-9)"])]),

S(30, ("Field lines of unequal charges", "Đường sức của các điện tích không bằng nhau"),
  r"""The number of lines leaving or entering a charge is proportional to its magnitude. Top left: two positive charges; the right one has more lines, so it is larger. Top right: the same for two negative charges. Bottom left: $+$ and $-$ with more lines ending on the $-$ charge, so $|q_-|>|q_+|$; the extra lines come in from far away. Bottom right: the $+$ charge is larger and its extra lines go off to infinity.

The puzzle on the right (the ?? boxes): count. About 16 lines leave the $+$ charge and only 8 of them end on the $-$ charge, so the charges are $+2q$ and $-q$. Seen from far away the pair looks like a single charge $+q$, and the lines spread out radially.""",
  r"""Số đường sức rời khỏi hoặc đi vào một điện tích tỉ lệ với độ lớn của nó. Trên trái: hai điện tích dương; điện tích bên phải có nhiều đường sức hơn nên lớn hơn. Trên phải: tương tự cho hai điện tích âm. Dưới trái: $+$ và $-$ nhưng có nhiều đường sức kết thúc ở điện tích $-$ hơn, nên $|q_-|>|q_+|$; các đường sức dư đi vào từ xa. Dưới phải: điện tích $+$ lớn hơn và các đường sức dư của nó đi ra vô cực.

Câu đố bên phải (các ô ??): hãy đếm. Khoảng 16 đường sức rời điện tích $+$ và chỉ 8 trong số đó kết thúc ở điện tích $-$, nên hai điện tích là $+2q$ và $-q$. Nhìn từ rất xa, cặp này giống một điện tích duy nhất $+q$, và các đường sức tỏa ra theo phương bán kính.""", 2,
  ex=[E(r"""Now $q_1=+4.0\ \mu\text{C}$ at $x=0$ and $q_2=-1.0\ \mu\text{C}$ at $x=0.30$ m. Where on the $x$ axis (other than infinity) is the net field zero?""",
        r"""Bây giờ $q_1=+4.0\ \mu\text{C}$ tại $x=0$ và $q_2=-1.0\ \mu\text{C}$ tại $x=0.30$ m. Tại điểm nào trên trục $x$ (ngoài vô cực) điện trường tổng bằng không?""",
        r"""$x=0.60$ m""",
        r"""Opposite signs: between the charges both fields point the same way ($+x$), so they cannot cancel there. The zero must lie **outside**, on the side of the smaller charge, i.e. $x>0.30$ m. There: $\frac{4.0}{x^2}=\frac{1.0}{(x-0.30)^2}$, so $\frac{2}{x}=\frac{1}{x-0.30}$, $2x-0.60=x$, $x=0.60$ m. Check: $kq_1/0.60^2=kq_2/0.30^2$.""",
        r"""Trái dấu: giữa hai điện tích cả hai điện trường cùng hướng ($+x$), nên không thể triệt tiêu ở đó. Điểm triệt tiêu phải nằm **bên ngoài**, về phía điện tích nhỏ hơn, tức $x>0.30$ m. Tại đó: $\frac{4.0}{x^2}=\frac{1.0}{(x-0.30)^2}$, nên $\frac{2}{x}=\frac{1}{x-0.30}$, $2x-0.60=x$, $x=0.60$ m. Kiểm tra: $kq_1/0.60^2=kq_2/0.30^2$.""",
        chk="rel(K_E*4e-6/0.60**2, K_E*1e-6/0.30**2, 1e-9)")]),

S(31, ("Field of a point charge", "Điện trường của điện tích điểm"),
  r"""Put a test charge $q_0$ at $P$, a distance $r$ from the source charge $Q$. Coulomb's force divided by $q_0$ gives
$$\vec E=\frac{\vec F}{q_0}=\frac{1}{4\pi\varepsilon_0}\frac{Q}{r^2}\,\hat r,$$
with $\hat r$ the unit vector from $Q$ toward $P$. Magnitude: $E=\frac{1}{4\pi\varepsilon_0}\frac{|Q|}{r^2}=k\frac{|Q|}{r^2}$, with $k=8.99\times10^{9}\ \text{N m}^2/\text{C}^2$ and $\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/(\text{N m}^2)$. Direction: radially **away** from a positive charge, radially **toward** a negative charge (the two small pictures).

Classic mistakes: writing $r$ instead of $r^2$; putting the minus sign of $Q$ into the magnitude and then flipping the arrow a second time; forgetting to convert cm to m and $\mu$C to C. (The slide's text says "charge $q$" in the magnitude line while the formula uses $Q$: they are the same source charge.)""",
  r"""Đặt điện tích thử $q_0$ tại $P$, cách điện tích nguồn $Q$ một khoảng $r$. Lực Coulomb chia cho $q_0$ cho
$$\vec E=\frac{\vec F}{q_0}=\frac{1}{4\pi\varepsilon_0}\frac{Q}{r^2}\,\hat r,$$
với $\hat r$ là vectơ đơn vị hướng từ $Q$ đến $P$. Độ lớn: $E=\frac{1}{4\pi\varepsilon_0}\frac{|Q|}{r^2}=k\frac{|Q|}{r^2}$, với $k=8.99\times10^{9}\ \text{N m}^2/\text{C}^2$ và $\varepsilon_0=8.85\times10^{-12}\ \text{C}^2/(\text{N m}^2)$. Hướng: theo phương bán kính **ra xa** điện tích dương, **hướng vào** điện tích âm (hai hình nhỏ).

Lỗi kinh điển: viết $r$ thay vì $r^2$; đưa dấu trừ của $Q$ vào độ lớn rồi lại đảo chiều mũi tên lần nữa; quên đổi cm sang m và $\mu$C sang C. (Dòng chữ trên slide ghi "điện tích $q$" ở công thức độ lớn trong khi công thức dùng $Q$: đó là cùng một điện tích nguồn.)""", 3,
  why=(r"""$E=k|Q|/r^2$ plus "away from $+$, toward $-$" is the building block of every field calculation in Chapters 2–4.""",
       r"""$E=k|Q|/r^2$ cùng quy tắc "ra xa $+$, hướng vào $-$" là viên gạch cơ bản của mọi phép tính điện trường trong Chương 2–4."""),
  ex=[E(r"""In the Bohr model the electron of hydrogen is $5.29\times10^{-11}$ m from the proton. What is the magnitude of the proton's electric field there? Which way does it point?""",
        r"""Trong mẫu Bohr, electron của nguyên tử hydro cách proton $5.29\times10^{-11}$ m. Độ lớn điện trường của proton tại đó bằng bao nhiêu? Nó hướng về đâu?""",
        (r"""$E\approx5.14\times10^{11}$ N/C, radially away from the proton""", r"""$E\approx5.14\times10^{11}$ N/C, hướng theo bán kính ra xa proton"""),
        r"""$E=k\frac{e}{r^2}=\frac{(8.99\times10^{9})(1.602\times10^{-19})}{(5.29\times10^{-11})^2}=\frac{1.440\times10^{-9}}{2.798\times10^{-21}}\approx5.14\times10^{11}$ N/C. The proton is positive, so $\vec E$ points radially outward, away from it.""",
        r"""$E=k\frac{e}{r^2}=\frac{(8.99\times10^{9})(1.602\times10^{-19})}{(5.29\times10^{-11})^2}=\frac{1.440\times10^{-9}}{2.798\times10^{-21}}\approx5.14\times10^{11}$ N/C. Proton mang điện dương nên $\vec E$ hướng theo bán kính ra xa proton.""",
        chk="rel(K_E*E_CH/(5.29e-11)**2, 5.14e11, 1e-2)")]),

S(32, ("Field of many charges: superposition", "Điện trường của nhiều điện tích: nguyên lý chồng chất"),
  r"""Forces from $N$ charges on $q_0$ add as vectors, $\vec F=\vec F_1+\dots+\vec F_N$; dividing by $q_0$, so do the fields:
$$\vec E=\vec E_1+\vec E_2+\dots+\vec E_N=\sum_i\frac{1}{4\pi\varepsilon_0}\frac{q_i}{r_i^2}\,\hat r_i .$$
Note: the slide writes $q_1$ inside the sum; it should be $q_i$, the charge of the $i$-th particle.

Method: (1) at the point, draw each $\vec E_i$: away from positive charges, toward negative ones (in the figure $\vec E_2$ points toward the negative $q_2$); (2) compute each magnitude $k|q_i|/r_i^2$; (3) resolve into $x$ and $y$ components; (4) add the components; (5) give the magnitude and the angle. Never add magnitudes unless the vectors are parallel.""",
  r"""Các lực do $N$ điện tích tác dụng lên $q_0$ cộng theo kiểu vectơ, $\vec F=\vec F_1+\dots+\vec F_N$; chia cho $q_0$, điện trường cũng vậy:
$$\vec E=\vec E_1+\vec E_2+\dots+\vec E_N=\sum_i\frac{1}{4\pi\varepsilon_0}\frac{q_i}{r_i^2}\,\hat r_i .$$
Lưu ý: slide viết $q_1$ trong dấu tổng; đúng ra phải là $q_i$, điện tích của hạt thứ $i$.

Phương pháp: (1) tại điểm xét, vẽ từng $\vec E_i$: ra xa điện tích dương, hướng vào điện tích âm (trên hình $\vec E_2$ hướng về $q_2$ âm); (2) tính từng độ lớn $k|q_i|/r_i^2$; (3) phân tích thành thành phần $x$ và $y$; (4) cộng các thành phần; (5) nêu độ lớn và góc. Không bao giờ cộng độ lớn trừ khi các vectơ song song.""", 3,
  why=(r""""Find the net field at a point due to two or three charges" is on the midterm every year; the marks are lost on directions, not on arithmetic.""",
       r""""Tìm điện trường tổng tại một điểm do hai hoặc ba điện tích gây ra" có trong đề giữa kỳ mỗi năm; điểm bị mất ở hướng vectơ chứ không phải ở phép tính."""),
  ex=[E(r"""$q_1=+2.0\ \mu\text{C}$ is at $x=0$ and $q_2=-3.0\ \mu\text{C}$ at $x=0.40$ m. Find the net electric field at the midpoint $x=0.20$ m.""",
        r"""$q_1=+2.0\ \mu\text{C}$ đặt tại $x=0$ và $q_2=-3.0\ \mu\text{C}$ tại $x=0.40$ m. Tìm điện trường tổng tại trung điểm $x=0.20$ m.""",
        (r"""$E\approx1.12\times10^{6}$ N/C, in the $+x$ direction""", r"""$E\approx1.12\times10^{6}$ N/C, theo chiều $+x$"""),
        r"""$\vec E_1$ points away from $q_1$: $+x$, $E_1=\frac{(8.99\times10^{9})(2.0\times10^{-6})}{0.20^2}=4.49\times10^{5}$ N/C. $\vec E_2$ points toward the negative $q_2$: also $+x$, $E_2=\frac{(8.99\times10^{9})(3.0\times10^{-6})}{0.20^2}=6.74\times10^{5}$ N/C. Parallel, so they add: $E=1.12\times10^{6}$ N/C along $+x$.""",
        r"""$\vec E_1$ hướng ra xa $q_1$: chiều $+x$, $E_1=\frac{(8.99\times10^{9})(2.0\times10^{-6})}{0.20^2}=4.49\times10^{5}$ N/C. $\vec E_2$ hướng về $q_2$ âm: cũng chiều $+x$, $E_2=\frac{(8.99\times10^{9})(3.0\times10^{-6})}{0.20^2}=6.74\times10^{5}$ N/C. Hai vectơ song song nên cộng trực tiếp: $E=1.12\times10^{6}$ N/C theo chiều $+x$.""",
        chk="rel(K_E*2e-6/0.20**2 + K_E*3e-6/0.20**2, 1.12e6, 1e-2)")]),

S(33, ("Checkpoint 2.1: question", "Checkpoint 2.1: câu hỏi"),
  r"""Ask the class: a proton p and an electron e sit on the $x$ axis; $S$ is to the left of the electron, $R$ between the two particles. What is the direction of the electron's field at $S$ and at $R$, and of the net field at $R$ and at $S$? Hint: the electron's field always points **toward** the electron, the proton's field **away** from the proton; the two charges have the same magnitude, and at $S$ the electron is much closer than the proton.""",
  r"""Hỏi cả lớp: một proton p và một electron e nằm trên trục $x$; $S$ ở bên trái electron, $R$ ở giữa hai hạt. Điện trường của electron tại $S$ và tại $R$ hướng về đâu, và điện trường tổng tại $R$ và tại $S$ hướng về đâu? Gợi ý: điện trường của electron luôn hướng **về phía** electron, của proton hướng **ra xa** proton; hai điện tích có cùng độ lớn, và tại $S$ electron gần hơn proton nhiều.""", 2),

S(34, ("Checkpoint 2.1: answers", "Checkpoint 2.1: đáp án"),
  r"""(a) At $S$ the electron's field points toward the electron: $+x$ (blue arrow $\vec E_{Se}$). (b) At $R$, also toward the electron: $-x$ ($\vec E_{Re}$). (c) At $R$ the proton's field points away from the proton, which is also $-x$; both fields add, so the net field at $R$ is along $-x$. (d) At $S$ the electron's field is $+x$ and the proton's is $-x$, but the electron is closer and the charges have equal magnitude, so $E_{Se}>E_{Sp}$: the net field at $S$ is along $+x$. Point at the arrow lengths in the bottom figures.""",
  r"""(a) Tại $S$ điện trường của electron hướng về electron: chiều $+x$ (mũi tên xanh $\vec E_{Se}$). (b) Tại $R$ cũng hướng về electron: chiều $-x$ ($\vec E_{Re}$). (c) Tại $R$ điện trường của proton hướng ra xa proton, tức cũng chiều $-x$; hai điện trường cộng lại, nên điện trường tổng tại $R$ theo chiều $-x$. (d) Tại $S$ điện trường của electron theo $+x$, của proton theo $-x$, nhưng electron gần hơn và hai điện tích bằng nhau về độ lớn, nên $E_{Se}>E_{Sp}$: điện trường tổng tại $S$ theo chiều $+x$. Chỉ vào độ dài các mũi tên ở hình dưới.""", 3,
  ex=[E(r"""For the same proton and electron, is there any point on the $x$ axis (other than infinity) where the net electric field is zero?""",
        r"""Với cùng proton và electron đó, có điểm nào trên trục $x$ (ngoài vô cực) mà điện trường tổng bằng không không?""",
        (r"""No""", r"""Không"""),
        r"""Between the particles both fields point toward the electron (same direction), so they add. Outside, the fields are opposite, but the point is always closer to one particle than to the other; with equal magnitudes $e$, the closer particle always gives the larger field. So the fields never cancel at a finite point. (For unequal opposite charges a zero exists outside, on the side of the smaller charge.)""",
        r"""Giữa hai hạt cả hai điện trường cùng hướng về electron nên cộng lại. Bên ngoài, hai điện trường ngược chiều, nhưng điểm xét luôn gần một hạt hơn hạt kia; vì hai điện tích cùng độ lớn $e$, hạt gần hơn luôn cho điện trường lớn hơn. Vậy điện trường không bao giờ triệt tiêu tại một điểm hữu hạn. (Với hai điện tích trái dấu khác độ lớn, có một điểm triệt tiêu ở bên ngoài, về phía điện tích nhỏ hơn.)""")]),

S(35, ("Example 2.1: net field of three charges (question)", "Ví dụ 2.1: điện trường tổng của ba điện tích (đề bài)"),
  r"""Three charges, each a distance $d$ from the origin: $q_1=+2Q$ at $30^\circ$ above the $-x$ axis, $q_2=-2Q$ at $30^\circ$ below the $+x$ axis, $q_3=-4Q$ at $30^\circ$ above the $+x$ axis. Find the net field at the empty origin. Before any algebra, ask the class to sketch the three field vectors at the origin. Hint: $\vec E_1$ points away from $q_1$ (down and to the right), $\vec E_2$ toward $q_2$ (also down and to the right, along the same line!), $\vec E_3$ toward $q_3$ (up and to the right).""",
  r"""Ba điện tích, mỗi điện tích cách gốc tọa độ một khoảng $d$: $q_1=+2Q$ ở góc $30^\circ$ phía trên trục $-x$, $q_2=-2Q$ ở góc $30^\circ$ phía dưới trục $+x$, $q_3=-4Q$ ở góc $30^\circ$ phía trên trục $+x$. Tìm điện trường tổng tại gốc tọa độ (điểm trống). Trước khi tính, yêu cầu lớp vẽ ba vectơ điện trường tại gốc. Gợi ý: $\vec E_1$ hướng ra xa $q_1$ (xuống dưới, sang phải), $\vec E_2$ hướng về $q_2$ (cũng xuống dưới, sang phải, trên cùng một đường thẳng!), $\vec E_3$ hướng về $q_3$ (lên trên, sang phải).""", 2),

S(36, ("Example 2.1: solution", "Ví dụ 2.1: lời giải"),
  r"""Magnitudes: $E_1=\frac{1}{4\pi\varepsilon_0}\frac{2Q}{d^2}$, $E_2=\frac{1}{4\pi\varepsilon_0}\frac{2Q}{d^2}$, $E_3=\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}$. Directions: $\vec E_1$ and $\vec E_2$ both lie along $(\cos30^\circ\,\hat i-\sin30^\circ\,\hat j)$, so together they give $\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}$ along that line; $\vec E_3$ has the same magnitude along $(\cos30^\circ\,\hat i+\sin30^\circ\,\hat j)$. The $y$ components cancel and the $x$ components add:
$$\vec E=\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}\,(2\cos30^\circ)\,\hat i=\frac{1}{4\pi\varepsilon_0}\frac{4\sqrt3\,Q}{d^2}\,\hat i\approx\frac{6.93\,Q}{4\pi\varepsilon_0 d^2}\,\hat i .$$
The trick to remember: two equal vectors placed symmetrically about an axis add up to a vector along that axis, of size $2E\cos\alpha$.""",
  r"""Độ lớn: $E_1=\frac{1}{4\pi\varepsilon_0}\frac{2Q}{d^2}$, $E_2=\frac{1}{4\pi\varepsilon_0}\frac{2Q}{d^2}$, $E_3=\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}$. Hướng: $\vec E_1$ và $\vec E_2$ cùng nằm theo $(\cos30^\circ\,\hat i-\sin30^\circ\,\hat j)$, nên gộp lại được $\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}$ theo hướng đó; $\vec E_3$ có cùng độ lớn theo hướng $(\cos30^\circ\,\hat i+\sin30^\circ\,\hat j)$. Các thành phần $y$ triệt tiêu, các thành phần $x$ cộng lại:
$$\vec E=\frac{1}{4\pi\varepsilon_0}\frac{4Q}{d^2}\,(2\cos30^\circ)\,\hat i=\frac{1}{4\pi\varepsilon_0}\frac{4\sqrt3\,Q}{d^2}\,\hat i\approx\frac{6.93\,Q}{4\pi\varepsilon_0 d^2}\,\hat i .$$
Mẹo cần nhớ: hai vectơ bằng nhau đặt đối xứng qua một trục thì tổng của chúng nằm dọc trục đó, có độ lớn $2E\cos\alpha$.""", 3,
  why=(r"""This is the model answer for a three-charge superposition problem: group parallel vectors first, then use symmetry.""",
       r"""Đây là lời giải mẫu cho bài chồng chất ba điện tích: gộp các vectơ song song trước, rồi dùng đối xứng."""),
  ex=[E(r"""Same geometry as Example 2.1, but $q_1=+Q$, $q_2=-Q$, $q_3=-2Q$ with $Q=1.0$ nC and $d=3.0$ cm. Find the net field at the origin.""",
        r"""Cùng hình học như Ví dụ 2.1, nhưng $q_1=+Q$, $q_2=-Q$, $q_3=-2Q$ với $Q=1.0$ nC và $d=3.0$ cm. Tìm điện trường tổng tại gốc tọa độ.""",
        (r"""$E=2\sqrt3\,kQ/d^2\approx3.46\times10^{4}$ N/C along $+x$""", r"""$E=2\sqrt3\,kQ/d^2\approx3.46\times10^{4}$ N/C theo chiều $+x$"""),
        r"""$E_1=E_2=kQ/d^2$, both along $(\cos30^\circ,-\sin30^\circ)$: together $2kQ/d^2$. $E_3=2kQ/d^2$ along $(\cos30^\circ,\sin30^\circ)$. The $y$ parts cancel; $E_x=2\cdot\frac{2kQ}{d^2}\cos30^\circ=\frac{2\sqrt3\,kQ}{d^2}=\frac{3.464\,(8.99\times10^{9})(1.0\times10^{-9})}{(0.030)^2}\approx3.46\times10^{4}$ N/C, along $+x$.""",
        r"""$E_1=E_2=kQ/d^2$, cùng theo $(\cos30^\circ,-\sin30^\circ)$: gộp lại $2kQ/d^2$. $E_3=2kQ/d^2$ theo $(\cos30^\circ,\sin30^\circ)$. Phần $y$ triệt tiêu; $E_x=2\cdot\frac{2kQ}{d^2}\cos30^\circ=\frac{2\sqrt3\,kQ}{d^2}=\frac{3.464\,(8.99\times10^{9})(1.0\times10^{-9})}{(0.030)^2}\approx3.46\times10^{4}$ N/C, theo chiều $+x$.""",
        chk=["rel(2*sqrt(3)*K_E*1e-9/0.03**2, 3.46e4, 1e-2)", "rel(2*(2*K_E*1e-9/0.03**2)*cos(pi/6), 3.46e4, 1e-2)"])]),

S(37, ("The electric dipole and its dipole moment", "Lưỡng cực điện và mômen lưỡng cực"),
  r"""An **electric dipole** is a pair of equal and opposite charges $\pm q$ a distance $d$ apart. Its **dipole moment** is $\vec p=q\vec d$, magnitude $p=qd$ in C·m, pointing **from the negative to the positive** charge. Careful: this is opposite to the field lines between the charges, which go from $+$ to $-$.

The water molecule is the everyday example: the oxygen side is slightly negative and the hydrogen side positive, so $\vec p$ points from O toward the middle of the two H atoms. In the field-line picture: at $P$ on the axis beyond $+q$ the field points along $\vec p$ (upward); at $N$, on the perpendicular bisector, the field points downward, opposite to $\vec p$.""",
  r"""**Lưỡng cực điện** là một cặp điện tích bằng nhau và trái dấu $\pm q$ cách nhau $d$. **Mômen lưỡng cực điện** của nó là $\vec p=q\vec d$, độ lớn $p=qd$ tính bằng C·m, hướng **từ điện tích âm sang điện tích dương**. Cẩn thận: hướng này ngược với đường sức giữa hai điện tích, vốn đi từ $+$ sang $-$.

Phân tử nước là ví dụ quen thuộc: phía nguyên tử oxy hơi âm, phía hydro dương, nên $\vec p$ hướng từ O về điểm giữa hai nguyên tử H. Trên hình đường sức: tại $P$ trên trục, phía ngoài $+q$, điện trường cùng hướng $\vec p$ (hướng lên); tại $N$, trên đường trung trực, điện trường hướng xuống, ngược với $\vec p$.""", 3,
  why=(r"""Dipoles come back in this lecture (torque, energy, microwave oven) and in Chapter 4 (potential of a dipole); the direction "from $-$ to $+$" is a common trap.""",
       r"""Lưỡng cực còn xuất hiện lại trong bài này (mômen lực, thế năng, lò vi sóng) và ở Chương 4 (điện thế của lưỡng cực); hướng "từ $-$ sang $+$" là một bẫy thường gặp.""")),

S(38, ("Dipole field on its axis: derivation", "Điện trường lưỡng cực trên trục: chứng minh"),
  r"""Put the dipole along the $z$ axis with its centre at the origin, $+q$ at $z=d/2$, $-q$ at $z=-d/2$; $P$ is on the axis at distance $z$ from the centre. $\vec E_{(+)}$ points up with $E_{(+)}=\frac{q}{4\pi\varepsilon_0(z-\frac12d)^2}$; $\vec E_{(-)}$ points down with $E_{(-)}=\frac{q}{4\pi\varepsilon_0(z+\frac12d)^2}$. The $+q$ charge is closer, so "up here the $+q$ field dominates" and $E=E_{(+)}-E_{(-)}$.

Factor out $\frac{q}{4\pi\varepsilon_0z^2}$: the bracket is $\frac{1}{(1-\frac{d}{2z})^2}-\frac{1}{(1+\frac{d}{2z})^2}=\frac{2d/z}{\left(1-(\frac{d}{2z})^2\right)^2}$. So, exactly,
$$E=\frac{qd}{2\pi\varepsilon_0z^3}\,\frac{1}{\left(1-(\frac{d}{2z})^2\right)^2}\qquad(z>d/2).$$""",
  r"""Đặt lưỡng cực dọc trục $z$, tâm tại gốc, $+q$ tại $z=d/2$, $-q$ tại $z=-d/2$; $P$ nằm trên trục, cách tâm một khoảng $z$. $\vec E_{(+)}$ hướng lên với $E_{(+)}=\frac{q}{4\pi\varepsilon_0(z-\frac12d)^2}$; $\vec E_{(-)}$ hướng xuống với $E_{(-)}=\frac{q}{4\pi\varepsilon_0(z+\frac12d)^2}$. Điện tích $+q$ gần hơn nên "ở phía trên điện trường của $+q$ chiếm ưu thế" và $E=E_{(+)}-E_{(-)}$.

Đưa $\frac{q}{4\pi\varepsilon_0z^2}$ ra ngoài: biểu thức trong ngoặc là $\frac{1}{(1-\frac{d}{2z})^2}-\frac{1}{(1+\frac{d}{2z})^2}=\frac{2d/z}{\left(1-(\frac{d}{2z})^2\right)^2}$. Vậy, chính xác,
$$E=\frac{qd}{2\pi\varepsilon_0z^3}\,\frac{1}{\left(1-(\frac{d}{2z})^2\right)^2}\qquad(z>d/2).$$""", 2),

S(39, ("Dipole field far away: the $1/z^3$ law", "Điện trường lưỡng cực ở xa: định luật $1/z^3$"),
  r"""For $z\gg d$, $\frac{d}{2z}\ll1$ and the denominator tends to 1 (this is equation (2.6) on the slide):
$$E=\frac{qd}{2\pi\varepsilon_0z^3}=\frac{1}{2\pi\varepsilon_0}\frac{p}{z^3},\qquad p=qd\ \ (\text{C m}).$$
The field falls as $1/z^3$, faster than the $1/z^2$ of a single charge, because from far away the two charges almost cancel. Only the product $p=qd$ matters: doubling $q$ and halving $d$ gives the same far field. On the axis the field points along $\vec p$. A common slip: on the axis the prefactor is $\frac{1}{2\pi\varepsilon_0}$ (that is $2k$), not $\frac{1}{4\pi\varepsilon_0}$.""",
  r"""Khi $z\gg d$, $\frac{d}{2z}\ll1$ và mẫu số tiến tới 1 (đây là phương trình (2.6) trên slide):
$$E=\frac{qd}{2\pi\varepsilon_0z^3}=\frac{1}{2\pi\varepsilon_0}\frac{p}{z^3},\qquad p=qd\ \ (\text{C m}).$$
Điện trường giảm theo $1/z^3$, nhanh hơn $1/z^2$ của một điện tích, vì nhìn từ xa hai điện tích gần như triệt tiêu nhau. Chỉ tích $p=qd$ là quan trọng: tăng gấp đôi $q$ và giảm một nửa $d$ cho cùng điện trường ở xa. Trên trục, điện trường cùng hướng $\vec p$. Lỗi hay gặp: trên trục hệ số là $\frac{1}{2\pi\varepsilon_0}$ (tức $2k$), không phải $\frac{1}{4\pi\varepsilon_0}$.""", 3,
  why=(r"""$p=qd$ and $E=2kp/z^3$ on the axis are standard exam formulas (cf. tutorial sheet, Halliday ch. 22 problems 18–20).""",
       r"""$p=qd$ và $E=2kp/z^3$ trên trục là công thức chuẩn trong đề thi (xem phiếu bài tập, Halliday ch. 22 bài 18–20)."""),
  ex=[E(r"""A dipole has charges $\pm1.0$ nC separated by $d=2.0$ mm. Find the field on its axis at $z=2.0$ cm from the centre (a) exactly, (b) with the far-field formula.""",
        r"""Một lưỡng cực gồm các điện tích $\pm1.0$ nC cách nhau $d=2.0$ mm. Tìm điện trường trên trục tại $z=2.0$ cm tính từ tâm (a) chính xác, (b) bằng công thức gần đúng ở xa.""",
        r"""(a) $4.52\times10^{3}$ N/C; (b) $4.49\times10^{3}$ N/C""",
        r"""(a) $E=kq\left[\frac{1}{(z-d/2)^2}-\frac{1}{(z+d/2)^2}\right]=(8.99\times10^{9})(1.0\times10^{-9})\left[\frac{1}{0.019^2}-\frac{1}{0.021^2}\right]=8.99\times(2770-2268)\approx4.52\times10^{3}$ N/C. (b) $E=\frac{2kqd}{z^3}=\frac{2(8.99\times10^{9})(1.0\times10^{-9})(2.0\times10^{-3})}{(0.020)^3}\approx4.49\times10^{3}$ N/C. With $z/d=10$ the approximation is only 0.5 % low.""",
        r"""(a) $E=kq\left[\frac{1}{(z-d/2)^2}-\frac{1}{(z+d/2)^2}\right]=(8.99\times10^{9})(1.0\times10^{-9})\left[\frac{1}{0.019^2}-\frac{1}{0.021^2}\right]=8.99\times(2770-2268)\approx4.52\times10^{3}$ N/C. (b) $E=\frac{2kqd}{z^3}=\frac{2(8.99\times10^{9})(1.0\times10^{-9})(2.0\times10^{-3})}{(0.020)^3}\approx4.49\times10^{3}$ N/C. Với $z/d=10$ phép gần đúng chỉ thấp hơn 0.5 %.""",
        chk=["rel(K_E*1e-9*(1/0.019**2 - 1/0.021**2), 4.52e3, 1e-2)", "rel(2*K_E*1e-9*2e-3/0.02**3, 4.49e3, 1e-2)"])]),

S(40, ("Example 2.2: sprites above thunderstorms (question)", "Ví dụ 2.2: sprite phía trên giông bão (đề bài)"),
  r"""Sprites are huge, brief red flashes high above big thunderstorms (photo a). They are linked to lightning that carries a large negative charge $-q$ from the ground up to the cloud base (b). Model (c): a vertical dipole with $-q$ at cloud height $h$ and $+q$ at depth $h$ below the ground, so the separation is $2h$ and the centre is at ground level. Data: $q=200$ C, $h=6$ km; find $E$ at $z_1=30$ km and $z_2=60$ km. Ask: what is $p$? Hint: $p=q(2h)$, and $z$ is measured from the dipole centre.""",
  r"""Sprite là những chớp sáng đỏ rất lớn và rất ngắn ở cao phía trên các cơn giông lớn (ảnh a). Chúng liên quan đến tia sét mang một lượng lớn điện tích âm $-q$ từ mặt đất lên chân mây (b). Mô hình (c): một lưỡng cực thẳng đứng với $-q$ ở độ cao $h$ của mây và $+q$ ở độ sâu $h$ dưới mặt đất, nên khoảng cách là $2h$ và tâm nằm ở mặt đất. Dữ kiện: $q=200$ C, $h=6$ km; tìm $E$ tại $z_1=30$ km và $z_2=60$ km. Hỏi lớp: $p$ bằng bao nhiêu? Gợi ý: $p=q(2h)$, và $z$ đo từ tâm lưỡng cực.""", 2),

S(41, ("Example 2.2: solution", "Ví dụ 2.2: lời giải"),
  r"""Far-field formula with $p=q\cdot2h=200\times1.2\times10^{4}=2.4\times10^{6}$ C·m:
$$E_1=\frac{1}{2\pi\varepsilon_0}\frac{q\,2h}{z_1^3}=\frac{2.4\times10^{6}}{2\pi(8.854\times10^{-12})(3\times10^{4})^3}\approx1.6\times10^{3}\ \text{N/C},$$
and since $z_2=2z_1$, $E_2=E_1/8\approx2.0\times10^{2}$ N/C. Note on accuracy: at 30 km, $z/(2h)$ is only 2.5, so the far-field law is rough there; the exact two-charge sum $kq\left[\frac{1}{(z-h)^2}-\frac{1}{(z+h)^2}\right]$ gives $1.73\times10^{3}$ N/C (about 8 % more), and $2.04\times10^{2}$ N/C at 60 km (2 % more). These fields are modest, but in the thin air at those heights the breakdown field is much lower than at sea level, so they can ionise the air and light up a sprite.""",
  r"""Công thức ở xa với $p=q\cdot2h=200\times1.2\times10^{4}=2.4\times10^{6}$ C·m:
$$E_1=\frac{1}{2\pi\varepsilon_0}\frac{q\,2h}{z_1^3}=\frac{2.4\times10^{6}}{2\pi(8.854\times10^{-12})(3\times10^{4})^3}\approx1.6\times10^{3}\ \text{N/C},$$
và vì $z_2=2z_1$ nên $E_2=E_1/8\approx2.0\times10^{2}$ N/C. Lưu ý về độ chính xác: ở 30 km, $z/(2h)$ chỉ bằng 2.5, nên định luật ở xa chỉ gần đúng thô; tổng chính xác của hai điện tích $kq\left[\frac{1}{(z-h)^2}-\frac{1}{(z+h)^2}\right]$ cho $1.73\times10^{3}$ N/C (lớn hơn khoảng 8 %), và $2.04\times10^{2}$ N/C ở 60 km (lớn hơn 2 %). Các điện trường này không lớn, nhưng trong không khí loãng ở độ cao đó điện trường đánh thủng thấp hơn nhiều so với ở mặt biển, nên chúng có thể ion hóa không khí và làm sprite phát sáng.""", 3,
  why=(r"""A realistic use of $E=2kp/z^3$: identify $p$ (here with separation $2h$, not $h$) and watch the cube when the distance doubles.""",
       r"""Một ứng dụng thực tế của $E=2kp/z^3$: xác định đúng $p$ (ở đây khoảng cách là $2h$, không phải $h$) và để ý lũy thừa bậc ba khi khoảng cách tăng gấp đôi."""),
  ex=[E(r"""A weaker lightning stroke moves $q=150$ C; model it as in Example 2.2 with $h=5.0$ km. Estimate the field at altitude $z=40$ km with the far-field formula.""",
        r"""Một tia sét yếu hơn chuyển $q=150$ C; mô hình hóa như Ví dụ 2.2 với $h=5.0$ km. Ước lượng điện trường ở độ cao $z=40$ km bằng công thức ở xa.""",
        r"""$E\approx4.2\times10^{2}$ N/C""",
        r"""$p=q\cdot2h=150\times1.0\times10^{4}=1.5\times10^{6}$ C·m. $E=\frac{2kp}{z^3}=\frac{2(8.99\times10^{9})(1.5\times10^{6})}{(4.0\times10^{4})^3}=\frac{2.70\times10^{16}}{6.4\times10^{13}}\approx4.2\times10^{2}$ N/C.""",
        r"""$p=q\cdot2h=150\times1.0\times10^{4}=1.5\times10^{6}$ C·m. $E=\frac{2kp}{z^3}=\frac{2(8.99\times10^{9})(1.5\times10^{6})}{(4.0\times10^{4})^3}=\frac{2.70\times10^{16}}{6.4\times10^{13}}\approx4.2\times10^{2}$ N/C.""",
        chk="rel(2*K_E*150*2*5e3/(4e4)**3, 4.2e2, 1e-2)")]),

S(42, ("Continuous charge distributions: the method", "Phân bố điện tích liên tục: phương pháp"),
  r"""When charge is spread over a rod, a ring or a disk, cut it into small elements $dq$. Each element is a point charge: $d\vec E=\frac{1}{4\pi\varepsilon_0}\frac{dq}{r^2}\hat r$, and the total field is the integral $\vec E=\int d\vec E$. The charge element depends on the geometry: line $dq=\lambda\,ds$ ($\lambda$ in C/m), surface $dq=\sigma\,dA$ ($\sigma$ in C/m²), volume $dq=\rho\,dV$ ($\rho$ in C/m³). The key warning: integrate **components**, not magnitudes, because $\hat r$ changes direction from one element to the next.""",
  r"""Khi điện tích phân bố trên một thanh, một vòng tròn hay một đĩa, ta chia nó thành các phần tử nhỏ $dq$. Mỗi phần tử là một điện tích điểm: $d\vec E=\frac{1}{4\pi\varepsilon_0}\frac{dq}{r^2}\hat r$, và điện trường tổng là tích phân $\vec E=\int d\vec E$. Phần tử điện tích tùy theo hình học: đường $dq=\lambda\,ds$ ($\lambda$ tính bằng C/m), mặt $dq=\sigma\,dA$ ($\sigma$ tính bằng C/m²), khối $dq=\rho\,dV$ ($\rho$ tính bằng C/m³). Cảnh báo chính: tích phân theo **thành phần**, không tích phân độ lớn, vì $\hat r$ đổi hướng từ phần tử này sang phần tử khác.""", 3,
  why=(r"""Every rod, ring, arc or disk problem starts here; choosing $dq$ and the right variable is half of the solution.""",
       r"""Mọi bài về thanh, vòng, cung tròn hay đĩa đều bắt đầu từ đây; chọn đúng $dq$ và đúng biến tích phân là đã xong một nửa lời giải.""")),

S(43, ("A field guide for lines of charge", "Hướng dẫn cho đường tích điện"),
  r"""Halliday's six steps, read them with the class. (1) Mark an element: arc length $ds$ for a circle, $dx$ along an axis for a straight line. (2) $dq=\lambda\,ds$ or $\lambda\,dx$, taken positive. (3) Draw $d\vec E$ at $P$: away from $dq$ if the charge is positive, toward it if negative. (4) Look for symmetry: which components cancel in pairs, which add. (5) Choose the variable: ring with $P$ on the axis, integrate over $s$; arc with $P$ at the centre, integrate over $\theta$; straight line with $P$ on its extension, integrate over $x$; straight line with $P$ off to the side, use $x$ and $y$ or an angle. (6) Replace $\lambda$ by $Q/L$ to give the answer in terms of the total charge.""",
  r"""Sáu bước của Halliday, hãy đọc cùng lớp. (1) Đánh dấu một phần tử: độ dài cung $ds$ với đường tròn, $dx$ dọc theo trục với đường thẳng. (2) $dq=\lambda\,ds$ hoặc $\lambda\,dx$, lấy dương. (3) Vẽ $d\vec E$ tại $P$: ra xa $dq$ nếu điện tích dương, hướng về $dq$ nếu âm. (4) Tìm đối xứng: thành phần nào triệt tiêu theo cặp, thành phần nào cộng lại. (5) Chọn biến: vòng tròn với $P$ trên trục, tích phân theo $s$; cung tròn với $P$ ở tâm, tích phân theo $\theta$; đường thẳng với $P$ trên phần kéo dài, tích phân theo $x$; đường thẳng với $P$ ở bên cạnh, dùng $x$ và $y$ hoặc một góc. (6) Thay $\lambda$ bằng $Q/L$ để biểu diễn kết quả theo điện tích tổng.""", 2,
  ex=[E(r"""A thin rod bent into a semicircle of radius $R=5.0$ cm carries a uniform charge $Q=3.0$ nC. Find the field at the centre of curvature. By what factor does the field change if all the charge is collapsed into a point at distance $R$? (cf. Halliday ch. 22, problem 29)""",
        r"""Một thanh mảnh uốn thành nửa đường tròn bán kính $R=5.0$ cm mang điện tích phân bố đều $Q=3.0$ nC. Tìm điện trường tại tâm cong. Nếu dồn toàn bộ điện tích thành một điểm cách tâm $R$ thì điện trường thay đổi bao nhiêu lần? (xem Halliday ch. 22, bài 29)""",
        (r"""$E=\dfrac{2kQ}{\pi R^2}\approx6.87\times10^{3}$ N/C; the point charge gives $\pi/2\approx1.57$ times more""", r"""$E=\dfrac{2kQ}{\pi R^2}\approx6.87\times10^{3}$ N/C; điện tích điểm cho điện trường lớn gấp $\pi/2\approx1.57$ lần"""),
        r"""$\lambda=Q/(\pi R)$, $dq=\lambda R\,d\theta$. Each element gives $dE=k\lambda R\,d\theta/R^2$. Put the symmetry axis along $x$: the perpendicular components cancel, the axial ones add: $E=\frac{k\lambda}{R}\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=\frac{2k\lambda}{R}=\frac{2kQ}{\pi R^2}=\frac{2(8.99\times10^{9})(3.0\times10^{-9})}{\pi(0.050)^2}\approx6.87\times10^{3}$ N/C. A point charge at $R$: $kQ/R^2$, ratio $\frac{kQ/R^2}{2kQ/(\pi R^2)}=\frac{\pi}{2}\approx1.57$.""",
        r"""$\lambda=Q/(\pi R)$, $dq=\lambda R\,d\theta$. Mỗi phần tử cho $dE=k\lambda R\,d\theta/R^2$. Đặt trục đối xứng dọc theo $x$: các thành phần vuông góc triệt tiêu, các thành phần dọc trục cộng lại: $E=\frac{k\lambda}{R}\int_{-\pi/2}^{\pi/2}\cos\theta\,d\theta=\frac{2k\lambda}{R}=\frac{2kQ}{\pi R^2}=\frac{2(8.99\times10^{9})(3.0\times10^{-9})}{\pi(0.050)^2}\approx6.87\times10^{3}$ N/C. Điện tích điểm tại $R$: $kQ/R^2$, tỉ số $\frac{kQ/R^2}{2kQ/(\pi R^2)}=\frac{\pi}{2}\approx1.57$.""",
        chk=["rel(2*K_E*3e-9/(pi*0.05**2), 6.87e3, 1e-2)", "rel((K_E*3e-9/0.05**2)/(2*K_E*3e-9/(pi*0.05**2)), 1.57, 1e-2)"])]),

S(44, ("Checkpoint 2.2: direction of the field from symmetry", "Checkpoint 2.2: hướng điện trường từ đối xứng"),
  r"""Ask first, then answer with symmetric pairs of elements. (a) Semicircle on the left of $P$, top half $-Q$, bottom half $+Q$. The top half pulls the field toward itself (up and to the left), the bottom half pushes it away from itself (up and to the right). The $x$ parts cancel, the $y$ parts add: $\vec E$ points along $+y$. (b) Straight rod, both halves $+Q$: the $y$ parts cancel, the $x$ parts add: $\vec E$ along $+x$. (c) Top half $+Q$, bottom half $-Q$: the top pushes $\vec E$ down and to the right, the bottom pulls it down and to the left: the $x$ parts cancel and $\vec E$ points along $-y$. Lesson: decide the direction by symmetry before integrating anything.""",
  r"""Hỏi trước, rồi trả lời bằng các cặp phần tử đối xứng. (a) Nửa vòng tròn bên trái $P$, nửa trên $-Q$, nửa dưới $+Q$. Nửa trên kéo điện trường về phía nó (lên trên, sang trái), nửa dưới đẩy điện trường ra xa nó (lên trên, sang phải). Phần $x$ triệt tiêu, phần $y$ cộng lại: $\vec E$ theo chiều $+y$. (b) Thanh thẳng, cả hai nửa $+Q$: phần $y$ triệt tiêu, phần $x$ cộng lại: $\vec E$ theo $+x$. (c) Nửa trên $+Q$, nửa dưới $-Q$: nửa trên đẩy $\vec E$ xuống dưới và sang phải, nửa dưới kéo xuống dưới và sang trái: phần $x$ triệt tiêu và $\vec E$ theo chiều $-y$. Bài học: xác định hướng bằng đối xứng trước khi tích phân bất cứ thứ gì.""", 2,
  ex=[E(r"""In figure (a), suppose both halves of the semicircle carry $+Q$. What is the direction of the net field at $P$?""",
        r"""Trong hình (a), giả sử cả hai nửa của nửa vòng tròn đều mang $+Q$. Điện trường tổng tại $P$ hướng về đâu?""",
        (r"""Along $+x$""", r"""Theo chiều $+x$"""),
        r"""All elements are positive, so each $d\vec E$ at $P$ points away from its element, i.e. into the right half-plane. Elements at equal heights above and below the axis give equal $y$ parts of opposite sign, which cancel; the $x$ parts are all positive. Net field: along $+x$.""",
        r"""Mọi phần tử đều dương nên mỗi $d\vec E$ tại $P$ hướng ra xa phần tử của nó, tức là vào nửa mặt phẳng bên phải. Các phần tử ở cùng độ cao phía trên và phía dưới trục cho phần $y$ bằng nhau và ngược dấu, triệt tiêu nhau; phần $x$ đều dương. Điện trường tổng: theo chiều $+x$.""")]),

S(45, ("Example 2.3: uniform line of charge (derivation)", "Ví dụ 2.3: thanh tích điện đều (chứng minh)"),
  r"""A rod of length $L$ along $z$, uniform $\lambda$; $P$ at perpendicular distance $x$ from its midpoint. An element $dz$ at height $z$ gives $dE=k\lambda\,dz/r^2$. By symmetry the $z$ components from elements at $+z$ and $-z$ cancel (see $\vec E_{+dz}$ and $\vec E_{-dz}$ in the figure); only $dE_x=dE\cos\theta$ survives, so $E=k\lambda\int_{-L/2}^{L/2}\frac{\cos\theta}{r^2}dz$.

Change the variable from $z$ to $\theta$ (the slide writes "$x\to\theta$", but $x$ is fixed; it is $z$ that is replaced): $z=x\tan\theta$, $dz=\frac{x\,d\theta}{\cos^2\theta}$, $\frac{1}{r^2}=\frac{\cos^2\theta}{x^2}$. Then $E=\frac{k\lambda}{x}\int_{-\theta_0}^{\theta_0}\cos\theta\,d\theta=\frac{2k\lambda}{x}\sin\theta_0$ with $\sin\theta_0=\frac{L/2}{\sqrt{x^2+(L/2)^2}}$.

Note: the boxed formula on this slide has the exponent $3/2$; the correct exponent is $1/2$:
$$E=\frac{2\lambda}{4\pi\varepsilon_0}\,\frac1x\,\frac{L/2}{\sqrt{x^2+(L/2)^2}} .$$
Quick unit check: $\frac{\lambda}{\varepsilon_0x}$ already has the units of N/C, so the remaining factor must be dimensionless; $\frac{L/2}{(x^2+L^2/4)^{3/2}}$ is not. The next slide shows the correct form.""",
  r"""Một thanh dài $L$ dọc trục $z$, mật độ đều $\lambda$; $P$ cách trung điểm thanh một khoảng vuông góc $x$. Phần tử $dz$ ở độ cao $z$ cho $dE=k\lambda\,dz/r^2$. Do đối xứng, các thành phần $z$ của những phần tử tại $+z$ và $-z$ triệt tiêu (xem $\vec E_{+dz}$ và $\vec E_{-dz}$ trên hình); chỉ còn $dE_x=dE\cos\theta$, nên $E=k\lambda\int_{-L/2}^{L/2}\frac{\cos\theta}{r^2}dz$.

Đổi biến từ $z$ sang $\theta$ (slide ghi "$x\to\theta$", nhưng $x$ cố định; biến được thay là $z$): $z=x\tan\theta$, $dz=\frac{x\,d\theta}{\cos^2\theta}$, $\frac{1}{r^2}=\frac{\cos^2\theta}{x^2}$. Khi đó $E=\frac{k\lambda}{x}\int_{-\theta_0}^{\theta_0}\cos\theta\,d\theta=\frac{2k\lambda}{x}\sin\theta_0$ với $\sin\theta_0=\frac{L/2}{\sqrt{x^2+(L/2)^2}}$.

Lưu ý: công thức đóng khung trên slide này có số mũ $3/2$; số mũ đúng là $1/2$:
$$E=\frac{2\lambda}{4\pi\varepsilon_0}\,\frac1x\,\frac{L/2}{\sqrt{x^2+(L/2)^2}} .$$
Kiểm tra nhanh bằng đơn vị: $\frac{\lambda}{\varepsilon_0x}$ đã có đơn vị N/C, nên thừa số còn lại phải không thứ nguyên; $\frac{L/2}{(x^2+L^2/4)^{3/2}}$ thì không phải vậy. Slide sau cho dạng đúng.""", 3,
  why=(r"""The angle substitution $z=x\tan\theta$ is the standard trick for straight lines of charge; the result and its long-rod limit are checked again with Gauss's law in Chapter 3.""",
       r"""Phép đổi biến góc $z=x\tan\theta$ là mẹo chuẩn cho đường thẳng tích điện; kết quả và giới hạn thanh dài sẽ được kiểm tra lại bằng định luật Gauss ở Chương 3."""),
  ex=[E(r"""A rod of length $L=20$ cm carries $Q=5.0$ nC uniformly. Find the field at a point $x=10$ cm from its midpoint, on the perpendicular bisector.""",
        r"""Một thanh dài $L=20$ cm mang điện tích $Q=5.0$ nC phân bố đều. Tìm điện trường tại điểm cách trung điểm thanh $x=10$ cm, trên đường trung trực.""",
        (r"""$E\approx3.18\times10^{3}$ N/C, perpendicular to the rod, away from it""", r"""$E\approx3.18\times10^{3}$ N/C, vuông góc với thanh, hướng ra xa thanh"""),
        r"""$\lambda=Q/L=25$ nC/m. $E=\frac{k\lambda L}{x\sqrt{x^2+(L/2)^2}}=\frac{kQ}{x\sqrt{x^2+(L/2)^2}}=\frac{(8.99\times10^{9})(5.0\times10^{-9})}{0.10\sqrt{0.10^2+0.10^2}}=\frac{44.9}{0.01414}\approx3.18\times10^{3}$ N/C. Compare: a point charge $Q$ at 10 cm would give $4.49\times10^{3}$ N/C; the rod's charge is on average farther away and partly at an angle.""",
        r"""$\lambda=Q/L=25$ nC/m. $E=\frac{k\lambda L}{x\sqrt{x^2+(L/2)^2}}=\frac{kQ}{x\sqrt{x^2+(L/2)^2}}=\frac{(8.99\times10^{9})(5.0\times10^{-9})}{0.10\sqrt{0.10^2+0.10^2}}=\frac{44.9}{0.01414}\approx3.18\times10^{3}$ N/C. So sánh: một điện tích điểm $Q$ ở cách 10 cm sẽ cho $4.49\times10^{3}$ N/C; điện tích của thanh trung bình ở xa hơn và một phần nằm xiên góc.""",
        chk=["rel(K_E*5e-9/(0.10*sqrt(0.10**2+0.10**2)), 3.18e3, 1e-2)", "rel(K_E*25e-9*Integral(0.10/(0.10**2+w**2)**Rational(3,2), (w, -0.10, 0.10)).evalf(), 3.18e3, 1e-2)"])]),

S(46, ("Line of charge: result and limiting cases", "Thanh tích điện: kết quả và các trường hợp giới hạn"),
  r"""The correct result:
$$E=\frac{1}{4\pi\varepsilon_0}\,\frac{\lambda L}{x\sqrt{x^2+(L/2)^2}},$$
perpendicular to the rod. Always test a result with limits. (1) $x\gg L$: the root becomes $x$, $E\approx\frac{1}{4\pi\varepsilon_0}\frac{\lambda L}{x^2}$, and $\lambda L$ is the total charge, so far away the rod behaves like a point charge. (2) $L\gg x$ (a very long rod, an "infinite line"): the root becomes $L/2$, so
$$E=\frac{\lambda}{2\pi\varepsilon_0x},$$
which falls only as $1/x$. (The symbol on the slide that looks like an equals sign with dots means "approximately equal".)""",
  r"""Kết quả đúng:
$$E=\frac{1}{4\pi\varepsilon_0}\,\frac{\lambda L}{x\sqrt{x^2+(L/2)^2}},$$
vuông góc với thanh. Luôn kiểm tra kết quả bằng các giới hạn. (1) $x\gg L$: căn thức trở thành $x$, $E\approx\frac{1}{4\pi\varepsilon_0}\frac{\lambda L}{x^2}$, và $\lambda L$ là điện tích tổng, nên ở xa thanh hành xử như một điện tích điểm. (2) $L\gg x$ (thanh rất dài, "đường thẳng vô hạn"): căn thức trở thành $L/2$, nên
$$E=\frac{\lambda}{2\pi\varepsilon_0x},$$
chỉ giảm theo $1/x$. (Ký hiệu trên slide trông như dấu bằng có chấm nghĩa là "xấp xỉ bằng".)""", 3,
  why=(r"""$E=\lambda/(2\pi\varepsilon_0 r)$ for a long line is one of the three standard fields (point, line, sheet) that every exam uses.""",
       r"""$E=\lambda/(2\pi\varepsilon_0 r)$ cho đường thẳng dài là một trong ba điện trường chuẩn (điểm, đường, mặt) mà đề thi nào cũng dùng."""),
  ex=[E(r"""A long straight wire carries $\lambda=3.0\ \mu\text{C/m}$. What is the field 5.0 cm from it? Is it below the breakdown field of air, $3\times10^{6}$ N/C?""",
        r"""Một dây thẳng dài mang $\lambda=3.0\ \mu\text{C/m}$. Điện trường cách dây 5.0 cm bằng bao nhiêu? Nó có nhỏ hơn điện trường đánh thủng của không khí, $3\times10^{6}$ N/C, không?""",
        (r"""$E\approx1.08\times10^{6}$ N/C; yes, below breakdown""", r"""$E\approx1.08\times10^{6}$ N/C; có, nhỏ hơn điện trường đánh thủng"""),
        r"""$E=\frac{\lambda}{2\pi\varepsilon_0x}=\frac{2k\lambda}{x}=\frac{2(8.99\times10^{9})(3.0\times10^{-6})}{0.050}\approx1.08\times10^{6}$ N/C, about a third of the breakdown field.""",
        r"""$E=\frac{\lambda}{2\pi\varepsilon_0x}=\frac{2k\lambda}{x}=\frac{2(8.99\times10^{9})(3.0\times10^{-6})}{0.050}\approx1.08\times10^{6}$ N/C, khoảng một phần ba điện trường đánh thủng.""",
        chk="rel(2*K_E*3e-6/0.05, 1.08e6, 1e-2)")]),

S(47, ("Line of charge: repeated page", "Thanh tích điện: trang lặp lại"),
  r"""This page repeats the previous slide unchanged. Use it to summarise: far from a rod we see a point charge ($1/x^2$), close to a long rod we see an infinite line ($1/x$).""",
  r"""Trang này lặp lại nguyên slide trước. Dùng nó để tóm tắt: ở xa thanh ta thấy một điện tích điểm ($1/x^2$), ở gần một thanh dài ta thấy một đường thẳng vô hạn ($1/x$).""", 1),

S(48, ("Ring of charge on its axis", "Vòng tròn tích điện, điện trường trên trục"),
  r"""A ring of radius $R$ with uniform $\lambda$, total charge $q=\lambda(2\pi R)$; $P$ on the axis at height $z$. Every element $ds=R\,d\phi$ is at the same distance $r=\sqrt{z^2+R^2}$ and makes the same angle $\theta$ with the axis. Components perpendicular to the axis cancel between opposite elements; only $dE\cos\theta$ along $z$ survives, with $\cos\theta=z/r$. Because $r$ and $\theta$ are the same for all elements, the integral over $\phi$ just gives $2\pi$:
$$E=\frac{1}{4\pi\varepsilon_0}\frac{\lambda(2\pi R)\,z}{(z^2+R^2)^{3/2}}=\frac{1}{4\pi\varepsilon_0}\frac{qz}{(z^2+R^2)^{3/2}} .$$
Checks: at the centre $z=0$ the field is zero (all contributions cancel); for $z\gg R$, $E\to kq/z^2$, a point charge. (The slide labels this "Exp. 2.3" again; it is the next example after the rod.)""",
  r"""Một vòng tròn bán kính $R$ có mật độ đều $\lambda$, điện tích tổng $q=\lambda(2\pi R)$; $P$ nằm trên trục ở độ cao $z$. Mọi phần tử $ds=R\,d\phi$ đều cách $P$ cùng một khoảng $r=\sqrt{z^2+R^2}$ và hợp với trục cùng một góc $\theta$. Các thành phần vuông góc với trục triệt tiêu giữa các phần tử đối diện; chỉ còn $dE\cos\theta$ dọc trục $z$, với $\cos\theta=z/r$. Vì $r$ và $\theta$ như nhau cho mọi phần tử, tích phân theo $\phi$ chỉ cho $2\pi$:
$$E=\frac{1}{4\pi\varepsilon_0}\frac{\lambda(2\pi R)\,z}{(z^2+R^2)^{3/2}}=\frac{1}{4\pi\varepsilon_0}\frac{qz}{(z^2+R^2)^{3/2}} .$$
Kiểm tra: tại tâm $z=0$ điện trường bằng không (mọi đóng góp triệt tiêu); khi $z\gg R$, $E\to kq/z^2$, như điện tích điểm. (Slide lại ghi "Exp. 2.3"; thực ra đây là ví dụ tiếp theo sau thanh.)""", 3,
  why=(r"""The ring on its axis is the most frequent continuous-distribution problem; it is also the building block of the disk on the next slide.""",
       r"""Vòng tròn trên trục là bài phân bố liên tục gặp nhiều nhất; nó cũng là viên gạch để tính đĩa ở slide sau."""),
  ex=[E(r"""A ring of radius $R=3.0$ cm carries $q=4.0$ nC uniformly. Find the field on its axis at $z=4.0$ cm from the centre.""",
        r"""Một vòng tròn bán kính $R=3.0$ cm mang điện tích $q=4.0$ nC phân bố đều. Tìm điện trường trên trục tại $z=4.0$ cm tính từ tâm.""",
        (r"""$E\approx1.15\times10^{4}$ N/C, along the axis, away from the ring""", r"""$E\approx1.15\times10^{4}$ N/C, dọc theo trục, hướng ra xa vòng"""),
        r"""$z^2+R^2=0.0016+0.0009=0.0025$ m², so $(z^2+R^2)^{3/2}=(0.050)^3=1.25\times10^{-4}$ m³. $E=\frac{kqz}{(z^2+R^2)^{3/2}}=\frac{(8.99\times10^{9})(4.0\times10^{-9})(0.040)}{1.25\times10^{-4}}\approx1.15\times10^{4}$ N/C.""",
        r"""$z^2+R^2=0.0016+0.0009=0.0025$ m², nên $(z^2+R^2)^{3/2}=(0.050)^3=1.25\times10^{-4}$ m³. $E=\frac{kqz}{(z^2+R^2)^{3/2}}=\frac{(8.99\times10^{9})(4.0\times10^{-9})(0.040)}{1.25\times10^{-4}}\approx1.15\times10^{4}$ N/C.""",
        chk="rel(K_E*4e-9*0.04/(0.04**2+0.03**2)**Rational(3,2), 1.15e4, 1e-2)"),
      E(r"""Charge is spread uniformly on a ring of radius $R=2.40$ cm. At what distance from the centre, along the axis, is the field magnitude largest? (cf. Halliday ch. 22, problem 28, on the tutorial sheet)""",
        r"""Điện tích phân bố đều trên một vòng tròn bán kính $R=2.40$ cm. Ở khoảng cách nào từ tâm, dọc theo trục, độ lớn điện trường cực đại? (xem Halliday ch. 22, bài 28, có trong phiếu bài tập)""",
        r"""$z=R/\sqrt2\approx1.70$ cm""",
        r"""Maximise $f(z)=\frac{z}{(z^2+R^2)^{3/2}}$: $f'(z)=\frac{(z^2+R^2)-3z^2}{(z^2+R^2)^{5/2}}=0$ gives $R^2=2z^2$, $z=R/\sqrt2=2.40/1.414\approx1.70$ cm. The field is zero at the centre, rises to this maximum, then falls like $1/z^2$.""",
        r"""Tìm cực đại của $f(z)=\frac{z}{(z^2+R^2)^{3/2}}$: $f'(z)=\frac{(z^2+R^2)-3z^2}{(z^2+R^2)^{5/2}}=0$ cho $R^2=2z^2$, $z=R/\sqrt2=2.40/1.414\approx1.70$ cm. Điện trường bằng không tại tâm, tăng đến cực đại này, rồi giảm như $1/z^2$.""",
        chk=["rel(0.024/sqrt(2), 0.0170, 1e-2)", "diff(z/(z**2+Rational(24,1000)**2)**Rational(3,2), z).subs(z, Rational(24,1000)/sqrt(2)).simplify() == 0"])]),

S(49, ("Example 2.4: uniformly charged disk", "Ví dụ 2.4: đĩa tích điện đều"),
  r"""A disk of radius $R$ with uniform surface density $\sigma$; $P$ on the axis at height $z$. Cut the disk into thin rings of radius $r$ and width $dr$ (green ring in the top view): $dq=\sigma(2\pi r\,dr)$. Each ring gives an axial field from the ring formula, $dE=\frac{1}{4\pi\varepsilon_0}\frac{dq\,z}{(z^2+r^2)^{3/2}}$, and all of them point the same way, so we simply add magnitudes:
$$E=\frac{\sigma z}{4\varepsilon_0}\int_0^R\frac{2r\,dr}{(z^2+r^2)^{3/2}} .$$
With $u=z^2+r^2$, $du=2r\,dr$, $\int u^{-3/2}du=-2u^{-1/2}$, which gives
$$E=\frac{\sigma}{2\varepsilon_0}\left[1-\frac{z}{\sqrt{z^2+R^2}}\right],$$
along the axis, away from the disk for $\sigma>0$. The idea "a disk is a stack of rings" is worth more than the formula.""",
  r"""Một đĩa bán kính $R$ có mật độ điện mặt đều $\sigma$; $P$ trên trục ở độ cao $z$. Chia đĩa thành các vành mỏng bán kính $r$, bề rộng $dr$ (vành xanh trên hình nhìn từ trên): $dq=\sigma(2\pi r\,dr)$. Mỗi vành cho một điện trường dọc trục theo công thức vòng tròn, $dE=\frac{1}{4\pi\varepsilon_0}\frac{dq\,z}{(z^2+r^2)^{3/2}}$, và tất cả cùng hướng, nên ta chỉ cần cộng độ lớn:
$$E=\frac{\sigma z}{4\varepsilon_0}\int_0^R\frac{2r\,dr}{(z^2+r^2)^{3/2}} .$$
Với $u=z^2+r^2$, $du=2r\,dr$, $\int u^{-3/2}du=-2u^{-1/2}$, ta được
$$E=\frac{\sigma}{2\varepsilon_0}\left[1-\frac{z}{\sqrt{z^2+R^2}}\right],$$
dọc theo trục, hướng ra xa đĩa khi $\sigma>0$. Ý tưởng "đĩa là chồng các vành tròn" đáng giá hơn bản thân công thức.""", 3,
  ex=[E(r"""A disk of radius $R=3.0$ cm has a uniform surface charge density $\sigma=4.0\ \mu\text{C/m}^2$. Find the field on its axis at $z=4.0$ cm.""",
        r"""Một đĩa bán kính $R=3.0$ cm có mật độ điện mặt đều $\sigma=4.0\ \mu\text{C/m}^2$. Tìm điện trường trên trục tại $z=4.0$ cm.""",
        r"""$E\approx4.52\times10^{4}$ N/C""",
        r"""$\frac{\sigma}{2\varepsilon_0}=\frac{4.0\times10^{-6}}{2(8.854\times10^{-12})}=2.26\times10^{5}$ N/C. $\sqrt{z^2+R^2}=0.050$ m, so $1-\frac{z}{\sqrt{z^2+R^2}}=1-0.80=0.20$. $E=0.20\times2.26\times10^{5}\approx4.52\times10^{4}$ N/C.""",
        r"""$\frac{\sigma}{2\varepsilon_0}=\frac{4.0\times10^{-6}}{2(8.854\times10^{-12})}=2.26\times10^{5}$ N/C. $\sqrt{z^2+R^2}=0.050$ m, nên $1-\frac{z}{\sqrt{z^2+R^2}}=1-0.80=0.20$. $E=0.20\times2.26\times10^{5}\approx4.52\times10^{4}$ N/C.""",
        chk="rel(4e-6/(2*EPS0)*(1-0.04/sqrt(0.04**2+0.03**2)), 4.52e4, 1e-2)")]),

S(50, ("Infinite sheet of charge", "Mặt phẳng tích điện vô hạn"),
  r"""If $R\gg z$ (a point very close to a large disk, or an infinite sheet), $\frac{z}{\sqrt{z^2+R^2}}\to0$ and
$$E=\frac{\sigma}{2\varepsilon_0},$$
the same at every distance and perpendicular to the sheet. That is why the lines on slide 28 are parallel and equally spaced. The middle line of the slide, $\frac{\sigma}{2\varepsilon_0}\left[1-\frac zR\right]$, is the first correction for a large but finite disk, valid when $z\ll R$.""",
  r"""Nếu $R\gg z$ (điểm rất gần một đĩa lớn, hoặc một mặt phẳng vô hạn), $\frac{z}{\sqrt{z^2+R^2}}\to0$ và
$$E=\frac{\sigma}{2\varepsilon_0},$$
như nhau ở mọi khoảng cách và vuông góc với mặt phẳng. Đó là lý do đường sức ở slide 28 song song và cách đều. Dòng giữa của slide, $\frac{\sigma}{2\varepsilon_0}\left[1-\frac zR\right]$, là hiệu chỉnh bậc nhất cho một đĩa lớn nhưng hữu hạn, đúng khi $z\ll R$.""", 3,
  why=(r"""$\sigma/(2\varepsilon_0)$ for one sheet and $\sigma/\varepsilon_0$ between two oppositely charged plates are used again for Gauss's law and for capacitors.""",
       r"""$\sigma/(2\varepsilon_0)$ cho một mặt phẳng và $\sigma/\varepsilon_0$ giữa hai bản tích điện trái dấu sẽ được dùng lại cho định luật Gauss và cho tụ điện."""),
  ex=[E(r"""(a) A large sheet carries $\sigma=3.0\ \mu\text{C/m}^2$. Find the field near it. (b) Two such sheets, $+\sigma$ and $-\sigma$, face each other as parallel plates. Find the field between them.""",
        r"""(a) Một mặt phẳng rộng mang $\sigma=3.0\ \mu\text{C/m}^2$. Tìm điện trường gần nó. (b) Hai mặt như vậy, $+\sigma$ và $-\sigma$, đặt song song đối diện nhau. Tìm điện trường giữa chúng.""",
        r"""(a) $1.69\times10^{5}$ N/C; (b) $3.39\times10^{5}$ N/C""",
        r"""(a) $E=\frac{\sigma}{2\varepsilon_0}=\frac{3.0\times10^{-6}}{2(8.854\times10^{-12})}\approx1.69\times10^{5}$ N/C. (b) Between the plates the field of $+\sigma$ (away from it) and the field of $-\sigma$ (toward it) point the same way, so they add: $E=\frac{\sigma}{\varepsilon_0}\approx3.39\times10^{5}$ N/C; outside they cancel.""",
        r"""(a) $E=\frac{\sigma}{2\varepsilon_0}=\frac{3.0\times10^{-6}}{2(8.854\times10^{-12})}\approx1.69\times10^{5}$ N/C. (b) Giữa hai bản, điện trường của $+\sigma$ (hướng ra xa nó) và của $-\sigma$ (hướng về nó) cùng chiều nên cộng lại: $E=\frac{\sigma}{\varepsilon_0}\approx3.39\times10^{5}$ N/C; bên ngoài chúng triệt tiêu.""",
        chk=["rel(3.0e-6/(2*EPS0), 1.69e5, 1e-2)", "rel(3.0e-6/EPS0, 3.39e5, 1e-2)"])]),

S(51, ("Example 2.5: dipole field on the perpendicular bisector", "Ví dụ 2.5: điện trường lưỡng cực trên đường trung trực"),
  r"""Here the dipole is vertical and $P$ is on the $x$ axis, the perpendicular bisector (the title "dipole along $x$-axis" is misleading: it is the point $P$, not the dipole, that lies on the $x$ axis). Both charges are at the same distance $r=\sqrt{(d/2)^2+x^2}$. $\vec E_+$ points away from $+q$ (down and right), $\vec E_-$ toward $-q$ (down and left): the $x$ components cancel and the vertical ones add:
$$E=2\,\frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\cos\theta,\quad\cos\theta=\frac{d/2}{r}\ \Rightarrow\ E=\frac{1}{4\pi\varepsilon_0}\frac{p}{\left[x^2+(d/2)^2\right]^{3/2}},$$
directed opposite to $\vec p$. For $x\gg d$: $E\approx\frac{1}{4\pi\varepsilon_0}\frac{p}{x^3}$. Again $1/x^3$, but only **half** of the on-axis value $\frac{1}{2\pi\varepsilon_0}\frac{p}{z^3}$ at the same distance.""",
  r"""Ở đây lưỡng cực thẳng đứng và $P$ nằm trên trục $x$, tức đường trung trực (tiêu đề "lưỡng cực dọc trục $x$" dễ gây hiểu lầm: chính điểm $P$, không phải lưỡng cực, nằm trên trục $x$). Hai điện tích cách $P$ cùng một khoảng $r=\sqrt{(d/2)^2+x^2}$. $\vec E_+$ hướng ra xa $+q$ (xuống dưới, sang phải), $\vec E_-$ hướng về $-q$ (xuống dưới, sang trái): các thành phần $x$ triệt tiêu, các thành phần thẳng đứng cộng lại:
$$E=2\,\frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\cos\theta,\quad\cos\theta=\frac{d/2}{r}\ \Rightarrow\ E=\frac{1}{4\pi\varepsilon_0}\frac{p}{\left[x^2+(d/2)^2\right]^{3/2}},$$
hướng ngược với $\vec p$. Khi $x\gg d$: $E\approx\frac{1}{4\pi\varepsilon_0}\frac{p}{x^3}$. Vẫn là $1/x^3$, nhưng chỉ bằng **một nửa** giá trị trên trục $\frac{1}{2\pi\varepsilon_0}\frac{p}{z^3}$ ở cùng khoảng cách.""", 3,
  why=(r"""The field of a dipole at a point on its bisector is a tutorial problem (Halliday ch. 22, problem 19); the factor 2 between axis and bisector is a classic multiple-choice trap.""",
       r"""Điện trường lưỡng cực tại một điểm trên đường trung trực là bài trong phiếu bài tập (Halliday ch. 22, bài 19); hệ số 2 giữa trục và trung trực là bẫy trắc nghiệm kinh điển."""),
  ex=[E(r"""A dipole has charges $\pm2.0$ nC separated by $d=4.0$ mm. Find the field at a point on the perpendicular bisector, $x=5.0$ cm from the centre, exactly and with the far-field approximation. Which way does it point?""",
        r"""Một lưỡng cực gồm các điện tích $\pm2.0$ nC cách nhau $d=4.0$ mm. Tìm điện trường tại một điểm trên đường trung trực, cách tâm $x=5.0$ cm, tính chính xác và bằng phép gần đúng ở xa. Nó hướng về đâu?""",
        (r"""Exact $574$ N/C, approximate $575$ N/C, antiparallel to $\vec p$""", r"""Chính xác $574$ N/C, gần đúng $575$ N/C, ngược chiều $\vec p$"""),
        r"""$p=qd=(2.0\times10^{-9})(4.0\times10^{-3})=8.0\times10^{-12}$ C·m. Exact: $E=\frac{kp}{(x^2+d^2/4)^{3/2}}=\frac{(8.99\times10^{9})(8.0\times10^{-12})}{(0.002504)^{3/2}}=\frac{0.0719}{1.253\times10^{-4}}\approx574$ N/C. Far field: $kp/x^3=0.0719/1.25\times10^{-4}\approx575$ N/C. Direction: parallel to the dipole axis, from the $+$ end toward the $-$ end, i.e. opposite to $\vec p$.""",
        r"""$p=qd=(2.0\times10^{-9})(4.0\times10^{-3})=8.0\times10^{-12}$ C·m. Chính xác: $E=\frac{kp}{(x^2+d^2/4)^{3/2}}=\frac{(8.99\times10^{9})(8.0\times10^{-12})}{(0.002504)^{3/2}}=\frac{0.0719}{1.253\times10^{-4}}\approx574$ N/C. Ở xa: $kp/x^3=0.0719/1.25\times10^{-4}\approx575$ N/C. Hướng: song song với trục lưỡng cực, từ đầu $+$ sang đầu $-$, tức ngược với $\vec p$.""",
        chk=["rel(K_E*2e-9*4e-3/(0.05**2+0.002**2)**Rational(3,2), 574, 1e-2)", "rel(K_E*2e-9*4e-3/0.05**3, 575, 1e-2)"])]),

S(52, ("Millikan: measuring the elementary charge", "Millikan: đo điện tích nguyên tố"),
  r"""Robert Millikan (1910–1913, Nobel Prize 1923) measured $e$. Oil drops sprayed into chamber A pick up charge; one drifts through the hole in plate $P_1$ into chamber C, where it is watched through a microscope. Switch S open: no field, the drop falls under gravity and air drag, and timing its fall gives its size and mass. Switch S closed: $P_1$ becomes positive, $P_2$ negative, so $\vec E$ points down; on a negative drop the force $q\vec E$ points **up** (the "(T)" on the slide is a font glitch for an upward arrow). Adjusting $E$ until the drop hangs still gives $|q|E=mg$, so $|q|=mg/E$. Every charge Millikan found was an integer multiple of $e=1.60\times10^{-19}$ C: charge is quantised.""",
  r"""Robert Millikan (1910–1913, giải Nobel 1923) đã đo $e$. Các giọt dầu phun vào buồng A bị nhiễm điện; một giọt lọt qua lỗ trên bản $P_1$ vào buồng C, nơi nó được quan sát qua kính hiển vi. Khi khóa S mở: không có điện trường, giọt rơi dưới tác dụng của trọng lực và lực cản không khí, và đo thời gian rơi cho biết kích thước và khối lượng của giọt. Khi khóa S đóng: $P_1$ tích điện dương, $P_2$ âm, nên $\vec E$ hướng xuống; với giọt mang điện âm, lực $q\vec E$ hướng **lên** (ký hiệu "(T)" trên slide là lỗi phông chữ của mũi tên hướng lên). Điều chỉnh $E$ đến khi giọt đứng yên thì $|q|E=mg$, nên $|q|=mg/E$. Mọi điện tích Millikan đo được đều là bội nguyên của $e=1.60\times10^{-19}$ C: điện tích bị lượng tử hóa.""", 2,
  ex=[E(r"""An oil drop of radius $1.20\ \mu\text{m}$ and density $880\ \text{kg/m}^3$ hangs motionless in Millikan's chamber when a downward field of $1.30\times10^{5}$ N/C is applied. Find its charge, in units of $e$. (cf. Halliday ch. 22, problem 39)""",
        r"""Một giọt dầu bán kính $1.20\ \mu\text{m}$, khối lượng riêng $880\ \text{kg/m}^3$ lơ lửng đứng yên trong buồng Millikan khi đặt điện trường hướng xuống $1.30\times10^{5}$ N/C. Tìm điện tích của giọt, tính theo $e$. (xem Halliday ch. 22, bài 39)""",
        r"""$q\approx-4.80\times10^{-19}\ \text{C}=-3e$""",
        r"""Mass: $m=\rho\cdot\frac43\pi r^3=880\cdot\frac43\pi(1.20\times10^{-6})^3=6.37\times10^{-15}$ kg; weight $mg=6.24\times10^{-14}$ N. Balance: $|q|E=mg$, $|q|=\frac{6.24\times10^{-14}}{1.30\times10^{5}}=4.80\times10^{-19}$ C $=3.0\,e$. The electric force must point up while $\vec E$ points down, so the charge is negative: $q=-3e$.""",
        r"""Khối lượng: $m=\rho\cdot\frac43\pi r^3=880\cdot\frac43\pi(1.20\times10^{-6})^3=6.37\times10^{-15}$ kg; trọng lượng $mg=6.24\times10^{-14}$ N. Cân bằng: $|q|E=mg$, $|q|=\frac{6.24\times10^{-14}}{1.30\times10^{5}}=4.80\times10^{-19}$ C $=3.0\,e$. Lực điện phải hướng lên trong khi $\vec E$ hướng xuống, nên điện tích âm: $q=-3e$.""",
        chk=["rel(880*Rational(4,3)*pi*(1.2e-6)**3*9.8/1.30e5, 4.80e-19, 1e-2)", "rel(880*Rational(4,3)*pi*(1.2e-6)**3*9.8/1.30e5/E_CH, 3, 1e-2)"])]),

S(53, ("A point charge in a field: ink-jet printing and sparks", "Điện tích điểm trong điện trường: máy in phun và tia lửa điện"),
  r"""A charge in a field feels $\vec F=q\vec E$, with $q=ne$. Ink-jet printer: drops from generator G get a charge in unit C, set by the computer's input signal; between the deflecting plates a uniform downward field pushes the negative drops upward, and the amount of charge decides where each drop lands on the paper. Electrical breakdown: if the field in air exceeds a critical value $E_C$ (about $3\times10^{6}$ N/C for dry air), it tears electrons off molecules; the freed electrons accelerate, collide with atoms and ionise them, the air conducts, and the excited atoms emit light: **sparks**. In the photo, the charged wires make such strong fields nearby that the surrounding air breaks down.""",
  r"""Một điện tích trong điện trường chịu lực $\vec F=q\vec E$, với $q=ne$. Máy in phun: các giọt mực từ bộ phát G được tích điện ở bộ phận C, lượng điện tích do tín hiệu từ máy tính quyết định; giữa hai bản làm lệch, điện trường đều hướng xuống đẩy các giọt âm lên trên, và lượng điện tích quyết định vị trí giọt rơi trên giấy. Sự đánh thủng điện: nếu điện trường trong không khí vượt quá một giá trị tới hạn $E_C$ (khoảng $3\times10^{6}$ N/C với không khí khô), nó bứt electron khỏi phân tử; các electron tự do được gia tốc, va chạm và ion hóa các nguyên tử khác, không khí trở nên dẫn điện, và các nguyên tử bị kích thích phát sáng: **tia lửa điện**. Trong ảnh, các sợi dây tích điện tạo điện trường mạnh đến mức không khí xung quanh bị đánh thủng.""", 2,
  ex=[E(r"""Air breaks down at about $E_C=3.0\times10^{6}$ N/C. In this field, what are the force on an electron and its acceleration? (cf. Halliday ch. 22, problem 42)""",
        r"""Không khí bị đánh thủng ở khoảng $E_C=3.0\times10^{6}$ N/C. Trong điện trường này, lực tác dụng lên một electron và gia tốc của nó bằng bao nhiêu? (xem Halliday ch. 22, bài 42)""",
        r"""$F\approx4.81\times10^{-13}$ N; $a\approx5.28\times10^{17}\ \text{m/s}^2$""",
        r"""$F=eE=(1.602\times10^{-19})(3.0\times10^{6})\approx4.81\times10^{-13}$ N, opposite to $\vec E$. $a=F/m_e=\frac{4.81\times10^{-13}}{9.11\times10^{-31}}\approx5.28\times10^{17}\ \text{m/s}^2$, about $5\times10^{16}$ times $g$: gravity is irrelevant for electrons.""",
        r"""$F=eE=(1.602\times10^{-19})(3.0\times10^{6})\approx4.81\times10^{-13}$ N, ngược chiều $\vec E$. $a=F/m_e=\frac{4.81\times10^{-13}}{9.11\times10^{-31}}\approx5.28\times10^{17}\ \text{m/s}^2$, gấp khoảng $5\times10^{16}$ lần $g$: trọng lực không đáng kể đối với electron.""",
        chk=["rel(E_CH*3.0e6, 4.81e-13, 1e-2)", "rel(E_CH*3.0e6/M_E, 5.28e17, 1e-2)"])]),

S(54, ("Deflection of a charged drop between plates", "Độ lệch của giọt tích điện giữa hai bản"),
  r"""Same set-up as a TV cathode-ray tube. Horizontal: no force, so the speed $v$ is constant and the time spent between plates of length $L$ is $t=L/v$. Vertical: $|q\vec E|\gg|m\vec g|$, so only the electric force counts; for a negative drop in a downward field it points up, $a=|q|E/m$ (the slide writes $F=-qE$ with $q<0$ and $E$ the magnitude, which is the same thing). Then
$$y=\tfrac12at^2=\frac{|q|E\,L^2}{2mv^2}.$$
Note: the figure marks $y$ at the paper, but $y=\frac12at^2$ with $t=L/v$ is the deflection at the **exit of the plates**; after the plates the drop flies straight at the exit angle, so the deflection on the paper is larger. It is projectile motion with $g$ replaced by $qE/m$.""",
  r"""Cùng cách bố trí như ống tia âm cực của TV. Phương ngang: không có lực, nên vận tốc $v$ không đổi và thời gian giọt đi qua hai bản dài $L$ là $t=L/v$. Phương thẳng đứng: $|q\vec E|\gg|m\vec g|$, nên chỉ tính lực điện; với giọt âm trong điện trường hướng xuống, lực hướng lên, $a=|q|E/m$ (slide viết $F=-qE$ với $q<0$ và $E$ là độ lớn, tức là như nhau). Khi đó
$$y=\tfrac12at^2=\frac{|q|E\,L^2}{2mv^2}.$$
Lưu ý: hình vẽ đánh dấu $y$ tại tờ giấy, nhưng $y=\frac12at^2$ với $t=L/v$ là độ lệch tại **lối ra của hai bản**; sau hai bản giọt bay thẳng theo góc ở lối ra, nên độ lệch trên giấy lớn hơn. Đây là chuyển động ném ngang với $g$ thay bằng $qE/m$.""", 3,
  why=(r""""An electron enters between two plates; find its deflection or exit velocity" is a standard exam problem; the method is exactly projectile motion.""",
       r""""Một electron bay vào giữa hai bản; tìm độ lệch hoặc vận tốc khi ra" là bài thi chuẩn; phương pháp đúng như chuyển động ném ngang."""),
  ex=[E(r"""An ink drop ($m=1.0\times10^{-10}$ kg, charge $-2.0\times10^{-13}$ C) enters plates of length $L=1.0$ cm at $v=20$ m/s; the field is $1.0\times10^{6}$ N/C downward. Find the deflection (a) at the exit of the plates, (b) on the paper, 2.0 cm beyond the plates.""",
        r"""Một giọt mực ($m=1.0\times10^{-10}$ kg, điện tích $-2.0\times10^{-13}$ C) bay vào hai bản dài $L=1.0$ cm với $v=20$ m/s; điện trường $1.0\times10^{6}$ N/C hướng xuống. Tìm độ lệch (a) tại lối ra của hai bản, (b) trên giấy, cách hai bản 2.0 cm.""",
        (r"""(a) $0.25$ mm; (b) $1.25$ mm (upward)""", r"""(a) $0.25$ mm; (b) $1.25$ mm (hướng lên)"""),
        r"""$a=\frac{|q|E}{m}=\frac{(2.0\times10^{-13})(1.0\times10^{6})}{1.0\times10^{-10}}=2.0\times10^{3}\ \text{m/s}^2$ upward; $t=L/v=5.0\times10^{-4}$ s. (a) $y_1=\frac12at^2=\frac12(2000)(5.0\times10^{-4})^2=2.5\times10^{-4}$ m $=0.25$ mm. (b) At the exit $v_y=at=1.0$ m/s; over the next 2.0 cm the time is $0.020/20=1.0\times10^{-3}$ s, adding $1.0\times10^{-3}$ m. Total $y=1.25$ mm.""",
        r"""$a=\frac{|q|E}{m}=\frac{(2.0\times10^{-13})(1.0\times10^{6})}{1.0\times10^{-10}}=2.0\times10^{3}\ \text{m/s}^2$ hướng lên; $t=L/v=5.0\times10^{-4}$ s. (a) $y_1=\frac12at^2=\frac12(2000)(5.0\times10^{-4})^2=2.5\times10^{-4}$ m $=0.25$ mm. (b) Tại lối ra $v_y=at=1.0$ m/s; trên quãng 2.0 cm tiếp theo thời gian là $0.020/20=1.0\times10^{-3}$ s, thêm $1.0\times10^{-3}$ m. Tổng $y=1.25$ mm.""",
        chk=["rel(Rational(1,2)*(2e-13*1e6/1e-10)*(0.01/20)**2, 2.5e-4, 1e-3)", "rel(Rational(1,2)*(2e-13*1e6/1e-10)*(0.01/20)**2 + 0.02*(2e-13*1e6/1e-10)*(0.01/20)/20, 1.25e-3, 1e-3)"])]),

S(55, ("Checkpoint 2.3: question", "Checkpoint 2.3: câu hỏi"),
  r"""The external field $\vec E$ points along $+x$; an electron sits on the $x$ axis. Ask: (a) the direction of the force on the electron; (b) the direction of its acceleration if it was moving along $y$ before entering the field; (c) whether its speed increases, decreases or stays constant if it was moving to the right. Hint: $\vec F=q\vec E$ with $q=-e$.""",
  r"""Điện trường ngoài $\vec E$ hướng theo $+x$; một electron nằm trên trục $x$. Hỏi: (a) hướng của lực tác dụng lên electron; (b) hướng gia tốc nếu trước khi vào điện trường nó đang chuyển động dọc theo $y$; (c) tốc độ tăng, giảm hay không đổi nếu nó đang chuyển động sang phải. Gợi ý: $\vec F=q\vec E$ với $q=-e$.""", 2),

S(56, ("Checkpoint 2.3: answers", "Checkpoint 2.3: đáp án"),
  r"""(a) $\vec F=-e\vec E$: along $-x$ (to the left), opposite to the field. (b) The force is still along $-x$ and constant, so the acceleration is along $-x$ only; the $y$ component of velocity is unchanged and the path is a parabola, like a projectile. Note: the slide says the electron "will accelerate in $x$ axis (in negative direction) in addition to $y$ axis"; there is **no** acceleration along $y$, only a constant $y$-velocity. (c) Moving to the right, along $\vec E$, the force is opposite to the velocity: the speed decreases (the electron stops, then comes back).""",
  r"""(a) $\vec F=-e\vec E$: theo chiều $-x$ (sang trái), ngược chiều điện trường. (b) Lực vẫn theo $-x$ và không đổi, nên gia tốc chỉ theo $-x$; thành phần vận tốc theo $y$ không đổi và quỹ đạo là parabol, như vật ném. Lưu ý: slide viết electron "sẽ có gia tốc theo trục $x$ (chiều âm) thêm vào trục $y$"; thực ra **không** có gia tốc theo $y$, chỉ có vận tốc theo $y$ không đổi. (c) Khi chuyển động sang phải, cùng chiều $\vec E$, lực ngược chiều vận tốc: tốc độ giảm (electron dừng lại rồi quay ngược lại).""", 3,
  why=(r"""For electrons the force is opposite to $\vec E$; forgetting the sign of $q$ is the most common error in this chapter.""",
       r"""Với electron, lực ngược chiều $\vec E$; quên dấu của $q$ là lỗi phổ biến nhất trong chương này."""),
  ex=[E(r"""An electron moving at $4.0\times10^{6}$ m/s enters a uniform field of $1.5\times10^{3}$ N/C, travelling along a field line in the direction that slows it down. How far does it go before stopping, and how long does that take? (cf. Halliday ch. 22, problem 40)""",
        r"""Một electron chuyển động với vận tốc $4.0\times10^{6}$ m/s bay vào điện trường đều $1.5\times10^{3}$ N/C, dọc theo một đường sức theo chiều làm nó chậm lại. Nó đi được bao xa trước khi dừng, và mất bao lâu? (xem Halliday ch. 22, bài 40)""",
        (r"""$3.03$ cm, in $1.52\times10^{-8}$ s""", r"""$3.03$ cm, trong $1.52\times10^{-8}$ s"""),
        r"""Deceleration $a=\frac{eE}{m_e}=\frac{(1.602\times10^{-19})(1.5\times10^{3})}{9.11\times10^{-31}}=2.64\times10^{14}\ \text{m/s}^2$. Distance $s=\frac{v^2}{2a}=\frac{(4.0\times10^{6})^2}{2(2.64\times10^{14})}\approx3.03\times10^{-2}$ m. Time $t=\frac va=\frac{4.0\times10^{6}}{2.64\times10^{14}}\approx1.52\times10^{-8}$ s.""",
        r"""Gia tốc hãm $a=\frac{eE}{m_e}=\frac{(1.602\times10^{-19})(1.5\times10^{3})}{9.11\times10^{-31}}=2.64\times10^{14}\ \text{m/s}^2$. Quãng đường $s=\frac{v^2}{2a}=\frac{(4.0\times10^{6})^2}{2(2.64\times10^{14})}\approx3.03\times10^{-2}$ m. Thời gian $t=\frac va=\frac{4.0\times10^{6}}{2.64\times10^{14}}\approx1.52\times10^{-8}$ s.""",
        chk=["rel((4.0e6)**2/(2*E_CH*1.5e3/M_E), 3.03e-2, 1e-2)", "rel(4.0e6/(E_CH*1.5e3/M_E), 1.52e-8, 1e-2)"])]),

S(57, ("Example 2.6: ink drop between plates (question)", "Ví dụ 2.6: giọt mực giữa hai bản (đề bài)"),
  r"""Read the data with the class: $m=1.3\times10^{-10}$ kg, negative charge of magnitude $Q=1.5\times10^{-13}$ C, initial speed $v_x=18$ m/s along $x$, plate length $L=1.6$ cm, uniform downward field $E=1.4\times10^{6}$ N/C, gravity neglected. Find the vertical deflection at the far edge of the plates. Ask: which way is the force, and what plays the role of $g$? Hint: negative charge in a downward field, so the force is upward; use $t=L/v_x$.""",
  r"""Đọc dữ kiện cùng lớp: $m=1.3\times10^{-10}$ kg, điện tích âm có độ lớn $Q=1.5\times10^{-13}$ C, vận tốc ban đầu $v_x=18$ m/s theo $x$, chiều dài bản $L=1.6$ cm, điện trường đều hướng xuống $E=1.4\times10^{6}$ N/C, bỏ qua trọng lực. Tìm độ lệch thẳng đứng tại mép xa của hai bản. Hỏi: lực hướng về đâu, và đại lượng nào đóng vai trò của $g$? Gợi ý: điện tích âm trong điện trường hướng xuống nên lực hướng lên; dùng $t=L/v_x$.""", 2),

S(58, ("Example 2.6: solution", "Ví dụ 2.6: lời giải"),
  r"""Force $\vec F=Q\vec E$ directly upward (negative charge, downward field); $a_y=\frac{QE}{m}=\frac{(1.5\times10^{-13})(1.4\times10^{6})}{1.3\times10^{-10}}=1.62\times10^{3}\ \text{m/s}^2$. Horizontal: $x=v_xt$, so $t=x/v_x$ and the path is the parabola $y=\frac{QE}{2mv_x^2}x^2$. At $x=L$:
$$y=\frac12\,\frac{(1.5\times10^{-13})(1.4\times10^{6})}{(1.3\times10^{-10})(18)^2}\,(1.6\times10^{-2})^2=6.4\times10^{-4}\ \text{m}=0.64\ \text{mm}.$$
Check the assumption: $mg=1.3\times10^{-9}$ N while $QE=2.1\times10^{-7}$ N, about 160 times larger, so neglecting gravity is justified.""",
  r"""Lực $\vec F=Q\vec E$ hướng thẳng lên (điện tích âm, điện trường hướng xuống); $a_y=\frac{QE}{m}=\frac{(1.5\times10^{-13})(1.4\times10^{6})}{1.3\times10^{-10}}=1.62\times10^{3}\ \text{m/s}^2$. Phương ngang: $x=v_xt$, nên $t=x/v_x$ và quỹ đạo là parabol $y=\frac{QE}{2mv_x^2}x^2$. Tại $x=L$:
$$y=\frac12\,\frac{(1.5\times10^{-13})(1.4\times10^{6})}{(1.3\times10^{-10})(18)^2}\,(1.6\times10^{-2})^2=6.4\times10^{-4}\ \text{m}=0.64\ \text{mm}.$$
Kiểm tra giả thiết: $mg=1.3\times10^{-9}$ N trong khi $QE=2.1\times10^{-7}$ N, lớn hơn khoảng 160 lần, nên bỏ qua trọng lực là hợp lý.""", 3,
  ex=[E(r"""With the same drop, speed and plates as in Example 2.6, what field magnitude would give a deflection of 1.0 mm at the far edge of the plates?""",
        r"""Với cùng giọt mực, vận tốc và hai bản như Ví dụ 2.6, cần điện trường có độ lớn bao nhiêu để độ lệch tại mép xa của hai bản là 1.0 mm?""",
        r"""$E\approx2.19\times10^{6}$ N/C""",
        r"""From $y=\frac{QEL^2}{2mv_x^2}$: $E=\frac{2mv_x^2y}{QL^2}=\frac{2(1.3\times10^{-10})(18)^2(1.0\times10^{-3})}{(1.5\times10^{-13})(1.6\times10^{-2})^2}=\frac{8.42\times10^{-11}}{3.84\times10^{-17}}\approx2.19\times10^{6}$ N/C. Careful: this is close to the breakdown field of air.""",
        r"""Từ $y=\frac{QEL^2}{2mv_x^2}$: $E=\frac{2mv_x^2y}{QL^2}=\frac{2(1.3\times10^{-10})(18)^2(1.0\times10^{-3})}{(1.5\times10^{-13})(1.6\times10^{-2})^2}=\frac{8.42\times10^{-11}}{3.84\times10^{-17}}\approx2.19\times10^{6}$ N/C. Cẩn thận: giá trị này đã gần điện trường đánh thủng của không khí.""",
        chk="rel(2*1.3e-10*18**2*1.0e-3/(1.5e-13*0.016**2), 2.19e6, 1e-2)")]),

S(59, ("A dipole in a uniform field: zero net force", "Lưỡng cực trong điện trường đều: hợp lực bằng không"),
  r"""The water molecule: oxygen has 8 protons, each hydrogen 1; the 10 electrons stay closer to the oxygen nucleus, so the oxygen side is slightly negative and the hydrogen side positive. The molecule has a permanent dipole moment, pointing from the O side to the H side (bond angle $105^\circ$; $\vec p$ is the sum of the two $\vec p_{OH}$). Model it as $\pm q$ a distance $d$ apart, with angle $\theta$ between $\vec p$ and $\vec E$. In a **uniform** field the force $q\vec E$ on $+q$ and $-q\vec E$ on $-q$ are equal and opposite: the net force is zero and the centre of mass does not accelerate. But the two forces do not act along the same line; they form a couple, which turns the dipole toward $\vec E$ (figure a).""",
  r"""Phân tử nước: oxy có 8 proton, mỗi hydro có 1; 10 electron ở gần hạt nhân oxy hơn, nên phía oxy hơi âm và phía hydro dương. Phân tử có mômen lưỡng cực vĩnh cửu, hướng từ phía O sang phía H (góc liên kết $105^\circ$; $\vec p$ là tổng của hai $\vec p_{OH}$). Mô hình hóa nó bằng $\pm q$ cách nhau $d$, với góc $\theta$ giữa $\vec p$ và $\vec E$. Trong điện trường **đều**, lực $q\vec E$ lên $+q$ và $-q\vec E$ lên $-q$ bằng nhau và ngược chiều: hợp lực bằng không và khối tâm không có gia tốc. Nhưng hai lực không cùng giá; chúng tạo thành một ngẫu lực, làm lưỡng cực quay về phía $\vec E$ (hình a).""", 3,
  why=(r""""Net force zero, torque not zero" is a favourite conceptual question; in a non-uniform field the net force is not zero, which is how charged objects attract neutral bits of paper.""",
       r""""Hợp lực bằng không nhưng mômen lực khác không" là câu hỏi khái niệm được ưa chuộng; trong điện trường không đều hợp lực khác không, đó là lý do vật tích điện hút được mẩu giấy trung hòa.""")),

S(60, ("Torque on a dipole", "Mômen lực tác dụng lên lưỡng cực"),
  r"""Take moments about the centre of mass, a distance $x$ from one charge along the dipole: $\tau=Fx\sin\theta+F(d-x)\sin\theta=Fd\sin\theta=qEd\sin\theta$, so
$$\tau=pE\sin\theta,\qquad\vec\tau=\vec p\times\vec E,$$
independent of where the pivot is. In figure (b), $\vec\tau$ points into the page ($\otimes$), which rotates $\vec p$ toward $\vec E$: clockwise here. If we measure $\theta$ counterclockwise from $\vec E$, the torque tends to decrease $\theta$, so we write $\tau=-pE\sin\theta$. The torque is largest at $\theta=90^\circ$ and zero at $0^\circ$ and $180^\circ$.""",
  r"""Lấy mômen đối với khối tâm, cách một điện tích một khoảng $x$ dọc theo lưỡng cực: $\tau=Fx\sin\theta+F(d-x)\sin\theta=Fd\sin\theta=qEd\sin\theta$, nên
$$\tau=pE\sin\theta,\qquad\vec\tau=\vec p\times\vec E,$$
không phụ thuộc vị trí trục quay. Trong hình (b), $\vec\tau$ hướng vào trong trang ($\otimes$), làm $\vec p$ quay về phía $\vec E$: ở đây là chiều kim đồng hồ. Nếu đo $\theta$ ngược chiều kim đồng hồ từ $\vec E$, mômen có xu hướng làm giảm $\theta$, nên ta viết $\tau=-pE\sin\theta$. Mômen lực lớn nhất khi $\theta=90^\circ$ và bằng không khi $0^\circ$ và $180^\circ$.""", 3,
  why=(r"""$\tau=pE\sin\theta$ is used again for the magnetic dipole ($\tau=\mu B\sin\theta$) in the magnetism chapters: same mathematics.""",
       r"""$\tau=pE\sin\theta$ sẽ được dùng lại cho lưỡng cực từ ($\tau=\mu B\sin\theta$) ở các chương từ học: cùng một toán học."""),
  ex=[E(r"""A dipole consists of $\pm2.0$ nC separated by 5.0 mm. It sits in a uniform field of $1.2\times10^{3}$ N/C with $\vec p$ at $30^\circ$ to $\vec E$. Find (a) $p$, (b) the torque, (c) the potential energy $U=-pE\cos\theta$. (cf. Halliday ch. 22, problems 56–57)""",
        r"""Một lưỡng cực gồm $\pm2.0$ nC cách nhau 5.0 mm. Nó nằm trong điện trường đều $1.2\times10^{3}$ N/C với $\vec p$ hợp với $\vec E$ góc $30^\circ$. Tìm (a) $p$, (b) mômen lực, (c) thế năng $U=-pE\cos\theta$. (xem Halliday ch. 22, bài 56–57)""",
        r"""(a) $1.0\times10^{-11}$ C·m; (b) $6.0\times10^{-9}$ N·m; (c) $-1.04\times10^{-8}$ J""",
        r"""(a) $p=qd=(2.0\times10^{-9})(5.0\times10^{-3})=1.0\times10^{-11}$ C·m. (b) $\tau=pE\sin30^\circ=(1.0\times10^{-11})(1.2\times10^{3})(0.5)=6.0\times10^{-9}$ N·m. (c) $U=-pE\cos30^\circ=-(1.2\times10^{-8})(0.866)\approx-1.04\times10^{-8}$ J.""",
        r"""(a) $p=qd=(2.0\times10^{-9})(5.0\times10^{-3})=1.0\times10^{-11}$ C·m. (b) $\tau=pE\sin30^\circ=(1.0\times10^{-11})(1.2\times10^{3})(0.5)=6.0\times10^{-9}$ N·m. (c) $U=-pE\cos30^\circ=-(1.2\times10^{-8})(0.866)\approx-1.04\times10^{-8}$ J.""",
        chk=["rel(2e-9*5e-3, 1.0e-11, 1e-9)", "rel(2e-9*5e-3*1.2e3*sin(pi/6), 6.0e-9, 1e-6)", "rel(-2e-9*5e-3*1.2e3*cos(pi/6), -1.04e-8, 1e-2)"])]),

S(61, ("Potential energy of a dipole", "Thế năng của lưỡng cực"),
  r"""Choose $U=0$ at $\theta=90^\circ$. The potential energy at angle $\theta$ is minus the work done by the field as the dipole turns from $90^\circ$ to $\theta$:
$$U=-W=-\int_{90^\circ}^{\theta}\tau\,d\theta'=\int_{90^\circ}^{\theta}pE\sin\theta'\,d\theta'=-pE\cos\theta=-\vec p\cdot\vec E .$$
Note: the slide writes the upper limit of the integral as $0$; it must be the variable angle $\theta$, otherwise the result would be a number and not a function of $\theta$. (The text line "rotated from $\theta$ to $90^\circ$" should also read "from $90^\circ$ to $\theta$".) $U$ is lowest, $-pE$, at $\theta=0$ (aligned: stable equilibrium) and highest, $+pE$, at $180^\circ$ (antiparallel: unstable). Work by the field: $W=-\Delta U$; work by an external agent that turns the dipole from rest to rest: $W_a=+\Delta U=U_f-U_i$.""",
  r"""Chọn $U=0$ tại $\theta=90^\circ$. Thế năng tại góc $\theta$ bằng trừ công của điện trường khi lưỡng cực quay từ $90^\circ$ đến $\theta$:
$$U=-W=-\int_{90^\circ}^{\theta}\tau\,d\theta'=\int_{90^\circ}^{\theta}pE\sin\theta'\,d\theta'=-pE\cos\theta=-\vec p\cdot\vec E .$$
Lưu ý: slide viết cận trên của tích phân là $0$; đúng ra phải là góc biến thiên $\theta$, nếu không kết quả sẽ là một con số chứ không phải hàm của $\theta$. (Dòng chữ "quay từ $\theta$ đến $90^\circ$" cũng nên đọc là "từ $90^\circ$ đến $\theta$".) $U$ nhỏ nhất, $-pE$, khi $\theta=0$ (cùng chiều: cân bằng bền) và lớn nhất, $+pE$, khi $180^\circ$ (ngược chiều: cân bằng không bền). Công của điện trường: $W=-\Delta U$; công của tác nhân bên ngoài quay lưỡng cực từ trạng thái nghỉ đến trạng thái nghỉ: $W_a=+\Delta U=U_f-U_i$.""", 3,
  why=(r"""$U=-\vec p\cdot\vec E$ and $W_a=U_f-U_i$ answer the typical question "how much work to turn the dipole"; the sign of $W$ versus $W_a$ is the usual trap.""",
       r"""$U=-\vec p\cdot\vec E$ và $W_a=U_f-U_i$ trả lời câu hỏi điển hình "cần bao nhiêu công để quay lưỡng cực"; dấu của $W$ so với $W_a$ là bẫy thường gặp."""),
  ex=[E(r"""A dipole with $p=4.0\times10^{-25}$ C·m is in a uniform field of 50 N/C, initially at $60^\circ$ to the field. How much work must an external agent do to turn it by $180^\circ$ (to $240^\circ$)? (cf. Halliday ch. 22, problem 59)""",
        r"""Một lưỡng cực có $p=4.0\times10^{-25}$ C·m nằm trong điện trường đều 50 N/C, ban đầu hợp với điện trường góc $60^\circ$. Tác nhân bên ngoài phải thực hiện công bao nhiêu để quay nó $180^\circ$ (đến $240^\circ$)? (xem Halliday ch. 22, bài 59)""",
        r"""$W_a=2.0\times10^{-23}$ J""",
        r"""$U_i=-pE\cos60^\circ=-(2.0\times10^{-23})(0.5)=-1.0\times10^{-23}$ J, using $pE=2.0\times10^{-23}$ J. $U_f=-pE\cos240^\circ=+1.0\times10^{-23}$ J. $W_a=U_f-U_i=2.0\times10^{-23}$ J. In general a $180^\circ$ turn from $\theta_i$ costs $2pE\cos\theta_i$.""",
        r"""$U_i=-pE\cos60^\circ=-(2.0\times10^{-23})(0.5)=-1.0\times10^{-23}$ J, với $pE=2.0\times10^{-23}$ J. $U_f=-pE\cos240^\circ=+1.0\times10^{-23}$ J. $W_a=U_f-U_i=2.0\times10^{-23}$ J. Tổng quát, quay $180^\circ$ từ $\theta_i$ tốn $2pE\cos\theta_i$.""",
        chk="rel(-4e-25*50*cos(240*pi/180) - (-4e-25*50*cos(60*pi/180)), 2.0e-23, 1e-6)")]),

S(62, ("Microwave cooking", "Nấu ăn bằng lò vi sóng"),
  r"""An application of the torque on a dipole. The magnetron of a microwave oven fills the cavity with an electric field that reverses billions of times per second (2.45 GHz). The torque $\vec p\times\vec E$ keeps flipping the water molecules in the food back and forth in a "frustrated attempt" to align with $\vec E$; the motion breaks hydrogen bonds and, through collisions, the field's energy becomes random thermal motion of the water and then of the food. The bottom diagram shows the dipole rotating as the field changes, its vertical component following a sine curve in time.""",
  r"""Một ứng dụng của mômen lực lên lưỡng cực. Bộ magnetron của lò vi sóng tạo trong buồng lò một điện trường đổi chiều hàng tỉ lần mỗi giây (2.45 GHz). Mômen lực $\vec p\times\vec E$ liên tục làm các phân tử nước trong thức ăn lật qua lật lại trong "nỗ lực vô vọng" để định hướng theo $\vec E$; chuyển động này phá vỡ các liên kết hydro và, qua va chạm, năng lượng của điện trường chuyển thành chuyển động nhiệt hỗn loạn của nước rồi của thức ăn. Hình phía dưới cho thấy lưỡng cực quay theo sự biến đổi của điện trường, thành phần thẳng đứng của nó biến thiên hình sin theo thời gian.""", 1),

S(63, ("Checkpoint 2.4: question", "Checkpoint 2.4: câu hỏi"),
  r"""Four orientations of a dipole in a field pointing to the right, each making the same angle $\theta$ with the field line. Ask the class to rank them by (a) the magnitude of the torque, (b) the potential energy, greatest first. Hint: first draw $\vec p$ for each one (from $-$ to $+$), then find the angle between $\vec p$ and $\vec E$: it is either $\theta$ or $180^\circ-\theta$.""",
  r"""Bốn hướng của một lưỡng cực trong điện trường hướng sang phải, mỗi hướng hợp với đường sức cùng một góc $\theta$. Yêu cầu lớp xếp hạng theo (a) độ lớn mômen lực, (b) thế năng, từ lớn nhất. Gợi ý: trước hết vẽ $\vec p$ cho từng trường hợp (từ $-$ sang $+$), rồi tìm góc giữa $\vec p$ và $\vec E$: góc đó là $\theta$ hoặc $180^\circ-\theta$.""", 2),

S(64, ("Checkpoint 2.4: answers", "Checkpoint 2.4: đáp án"),
  r"""In (1) and (3) $\vec p$ points to the left (up-left and down-left), at $180^\circ-\theta$ from $\vec E$; in (2) and (4) it points to the right, at angle $\theta$. (a) $\tau=pE\sin(180^\circ-\theta)=pE\sin\theta$ for all four: (1)=(2)=(3)=(4). (b) $U=-pE\cos(180^\circ-\theta)=+pE\cos\theta$ for (1) and (3), and $U=-pE\cos\theta$ for (2) and (4). Ranking: (1)=(3) > (2)=(4). The dipoles pointing against the field have the higher energy, and the field turns them back toward alignment.""",
  r"""Ở (1) và (3) $\vec p$ hướng sang trái (lên-trái và xuống-trái), hợp với $\vec E$ góc $180^\circ-\theta$; ở (2) và (4) nó hướng sang phải, hợp góc $\theta$. (a) $\tau=pE\sin(180^\circ-\theta)=pE\sin\theta$ cho cả bốn: (1)=(2)=(3)=(4). (b) $U=-pE\cos(180^\circ-\theta)=+pE\cos\theta$ cho (1) và (3), và $U=-pE\cos\theta$ cho (2) và (4). Xếp hạng: (1)=(3) > (2)=(4). Các lưỡng cực hướng ngược điện trường có năng lượng cao hơn, và điện trường làm chúng quay trở lại định hướng theo trường.""", 3),

S(65, ("Example 2.7: torque and energy of a water molecule", "Ví dụ 2.7: mômen lực và năng lượng của phân tử nước"),
  r"""Data: $p=6.2\times10^{-30}$ C·m for water vapour. (a) Treat the molecule as $\pm10e$ (its 10 protons and 10 electrons): $d=\frac{p}{10e}=\frac{6.2\times10^{-30}}{10\times1.6\times10^{-19}}=3.9\times10^{-12}$ m $=3.9$ pm, tiny compared with the O–H bond length (about 96 pm): the electron cloud is shifted only slightly. (b) In $E=1.5\times10^{4}$ N/C the maximum torque (at $90^\circ$) is $\tau_{max}=pE=9.3\times10^{-26}$ N·m. (c) Turning by $180^\circ$ from $\theta=0$: $W_a=U(180^\circ)-U(0)=(+pE)-(-pE)=2pE=1.9\times10^{-25}$ J. Note: the slide writes "$-(pE\cos0)$"; it should be "$-(-pE\cos0^\circ)$", and the final $2pE$ is right. For scale, the thermal energy $k_BT$ at room temperature is about $4\times10^{-21}$ J, far larger, so such a field only slightly aligns the molecules.""",
  r"""Dữ kiện: $p=6.2\times10^{-30}$ C·m đối với hơi nước. (a) Coi phân tử như $\pm10e$ (10 proton và 10 electron của nó): $d=\frac{p}{10e}=\frac{6.2\times10^{-30}}{10\times1.6\times10^{-19}}=3.9\times10^{-12}$ m $=3.9$ pm, rất nhỏ so với độ dài liên kết O–H (khoảng 96 pm): đám mây electron chỉ bị lệch rất ít. (b) Trong $E=1.5\times10^{4}$ N/C mômen lực cực đại (tại $90^\circ$) là $\tau_{max}=pE=9.3\times10^{-26}$ N·m. (c) Quay $180^\circ$ từ $\theta=0$: $W_a=U(180^\circ)-U(0)=(+pE)-(-pE)=2pE=1.9\times10^{-25}$ J. Lưu ý: slide viết "$-(pE\cos0)$"; đúng ra phải là "$-(-pE\cos0^\circ)$", còn kết quả cuối $2pE$ thì đúng. Để so sánh, năng lượng nhiệt $k_BT$ ở nhiệt độ phòng khoảng $4\times10^{-21}$ J, lớn hơn rất nhiều, nên điện trường như vậy chỉ định hướng các phân tử rất ít.""", 3,
  why=(r"""A complete exam-style dipole problem in three lines: $p=qd$, $\tau_{max}=pE$, $W_a=2pE$ for a half turn from alignment.""",
       r"""Một bài lưỡng cực kiểu đề thi hoàn chỉnh trong ba dòng: $p=qd$, $\tau_{max}=pE$, $W_a=2pE$ cho nửa vòng quay từ vị trí cùng chiều."""),
  ex=[E(r"""An HCl molecule has $p=3.6\times10^{-30}$ C·m. (a) If it is modelled as charges $\pm e$, how far apart are they? (b) What is the maximum torque in a field of $2.5\times10^{4}$ N/C? (c) How much work turns it from $\theta=0$ to $180^\circ$?""",
        r"""Phân tử HCl có $p=3.6\times10^{-30}$ C·m. (a) Nếu mô hình hóa nó bằng các điện tích $\pm e$, chúng cách nhau bao xa? (b) Mômen lực cực đại trong điện trường $2.5\times10^{4}$ N/C là bao nhiêu? (c) Cần công bao nhiêu để quay nó từ $\theta=0$ đến $180^\circ$?""",
        r"""(a) $2.25\times10^{-11}$ m; (b) $9.0\times10^{-26}$ N·m; (c) $1.8\times10^{-25}$ J""",
        r"""(a) $d=p/e=\frac{3.6\times10^{-30}}{1.602\times10^{-19}}\approx2.25\times10^{-11}$ m (22.5 pm). (b) $\tau_{max}=pE=(3.6\times10^{-30})(2.5\times10^{4})=9.0\times10^{-26}$ N·m. (c) $W_a=2pE=1.8\times10^{-25}$ J.""",
        r"""(a) $d=p/e=\frac{3.6\times10^{-30}}{1.602\times10^{-19}}\approx2.25\times10^{-11}$ m (22.5 pm). (b) $\tau_{max}=pE=(3.6\times10^{-30})(2.5\times10^{4})=9.0\times10^{-26}$ N·m. (c) $W_a=2pE=1.8\times10^{-25}$ J.""",
        chk=["rel(3.6e-30/E_CH, 2.25e-11, 1e-2)", "rel(3.6e-30*2.5e4, 9.0e-26, 1e-6)", "rel(2*3.6e-30*2.5e4, 1.8e-25, 1e-6)"])]),
]
