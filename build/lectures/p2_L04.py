# -*- coding: utf-8 -*-
"""Physics II, Lecture L04 (Part A slides 96-126 of 126): electric potential energy, conservative forces, energy conservation,
equipotential surfaces, potential of point charges, groups of charges, a dipole and continuous distributions, field from potential,
potential energy of a system of charges, charged isolated conductors."""
from lec_lib import S, E

LECTURE = dict(id="L04", pages=31,
    title=("Electric potential: potential energy, potential of charge distributions, field from potential",
           "Điện thế: thế năng điện, điện thế của các phân bố điện tích, điện trường suy từ điện thế"),
    chapter="Chapter 4 · Electric potential (Part A slides 96–126 of 126) · Chương 4 · Điện thế (slide 96–126 trên 126)",
    books="Halliday ch. 24 · Young and Freedman ch. 23",
    intro=(r"""This lecture is Chapter 4 of Part A (Dr. Le Minh Tien's electrostatics deck), the last chapter of electrostatics and of the midterm material. It replaces the vector field $\vec E$ by a scalar, the **electric potential** $V$, and works with energy instead of forces.

- Slides 96–105 (4.1): potential energy by analogy with gravity, conservative forces, $W=-\Delta U$, the energy $U=kq_1q_2/r$ of two point charges, conservation of mechanical energy.
- Slide 106 (4.2): equipotential surfaces in a uniform field.
- Slides 107–120 (4.3): potential from the field, $V_f-V_i=-\int\vec E\cdot d\vec s$ (Example 4.1); potential of a point charge $V=kq/r$; superposition (Examples 4.2 and 4.3); the dipole; continuous distributions (line of charge, disk).
- Slides 121–122 (4.4): the field from the potential, $E_s=-\partial V/\partial s$ (Example 4.4).
- Slides 123–125 (4.5): potential energy of a system of charges (Example 4.5) and energy conservation (Example 4.6, alpha particle and gold nucleus).
- Slide 126 (4.6): a charged isolated conductor is an equipotential. The deck ends here: slides 121–126 are content slides and worked examples, not a summary.

Teaching plan: spend the first part on signs ($W=-\Delta U$, $\Delta U=q\Delta V$, which way positive and negative charges move), because almost every mistake in this chapter is a sign mistake. Then practise both directions, $\vec E\to V$ (integrate) and $V\to\vec E$ (differentiate). Finish with energy conservation (speeds, closest approach, energy to assemble charges), the most typical midterm questions. Constants used below, as on the slides: $k=\frac1{4\pi\varepsilon_0}=8.99\times10^{9}\ \mathrm{N\,m^2/C^2}$, $\varepsilon_0=8.85\times10^{-12}\ \mathrm{C^2/(N\,m^2)}$, $e=1.60\times10^{-19}$ C.""",
           r"""Bài này là Chương 4 của Phần A (bộ slide tĩnh điện của TS. Lê Minh Tiến), chương cuối của tĩnh điện và của phần thi giữa kỳ. Ta thay trường vectơ $\vec E$ bằng một đại lượng vô hướng, **điện thế** $V$, và làm việc với năng lượng thay vì lực.

- Slide 96–105 (4.1): thế năng qua phép so sánh với trọng trường, lực bảo toàn, $W=-\Delta U$, thế năng $U=kq_1q_2/r$ của hai điện tích điểm, định luật bảo toàn cơ năng.
- Slide 106 (4.2): mặt đẳng thế trong điện trường đều.
- Slide 107–120 (4.3): điện thế suy từ điện trường, $V_f-V_i=-\int\vec E\cdot d\vec s$ (Ví dụ 4.1); điện thế của điện tích điểm $V=kq/r$; nguyên lý chồng chất (Ví dụ 4.2 và 4.3); lưỡng cực điện; phân bố điện tích liên tục (thanh tích điện, đĩa tích điện).
- Slide 121–122 (4.4): điện trường suy từ điện thế, $E_s=-\partial V/\partial s$ (Ví dụ 4.4).
- Slide 123–125 (4.5): thế năng của hệ điện tích (Ví dụ 4.5) và bảo toàn năng lượng (Ví dụ 4.6, hạt alpha và hạt nhân vàng).
- Slide 126 (4.6): vật dẫn tích điện cô lập là một khối đẳng thế. Bộ slide kết thúc ở đây: slide 121–126 là nội dung và ví dụ giải mẫu, không phải phần tóm tắt.

Kế hoạch giảng: dành phần đầu cho dấu ($W=-\Delta U$, $\Delta U=q\Delta V$, điện tích dương và âm chuyển động về phía nào), vì hầu hết lỗi trong chương này là lỗi dấu. Sau đó luyện cả hai chiều, $\vec E\to V$ (tích phân) và $V\to\vec E$ (đạo hàm). Kết thúc bằng các bài bảo toàn năng lượng (vận tốc, khoảng cách gần nhất, năng lượng để lắp ráp hệ điện tích), dạng bài điển hình nhất của đề giữa kỳ. Các hằng số dùng bên dưới, giống trên slide: $k=\frac1{4\pi\varepsilon_0}=8.99\times10^{9}\ \mathrm{N\,m^2/C^2}$, $\varepsilon_0=8.85\times10^{-12}\ \mathrm{C^2/(N\,m^2)}$, $e=1.60\times10^{-19}$ C."""))

SLIDES = [
S(96, ("Gravitational and electric potential energy side by side", "Thế năng hấp dẫn và thế năng điện đặt cạnh nhau"),
  r"""Chapter 4 opens with an analogy. On the left a mass $m$ between two levels feels $\vec F=m\vec g$, pointing down from the high level to the low level; on the right a charge $+Q$ between a positive and a negative plate feels $\vec F=q\vec E$, pointing from the $+$ plate to the $-$ plate. Just as a stone falls from high to low gravitational potential energy, a positive charge is pushed from **high** to **low electric potential**. Keep this picture: when the charge moves "downhill" the field does positive work and the potential energy drops. One difference to stress now: a negative charge feels a force opposite to $\vec E$, so it "falls" towards high potential.""",
  r"""Chương 4 mở đầu bằng một phép so sánh. Bên trái, vật khối lượng $m$ giữa hai mức chịu lực $\vec F=m\vec g$ hướng xuống, từ mức cao về mức thấp; bên phải, điện tích $+Q$ giữa một bản dương và một bản âm chịu lực $\vec F=q\vec E$ hướng từ bản $+$ sang bản $-$. Giống như hòn đá rơi từ nơi thế năng hấp dẫn cao xuống nơi thấp, điện tích dương bị đẩy từ nơi có **điện thế cao** về nơi có **điện thế thấp**. Hãy giữ hình ảnh này: khi điện tích đi "xuống dốc", điện trường sinh công dương và thế năng giảm. Một khác biệt cần nhấn mạnh ngay: điện tích âm chịu lực ngược chiều $\vec E$, nên nó "rơi" về phía điện thế cao.""", 2,
  ex=[E(r"""Between the plates of slide 96 a proton and an electron are released from rest. Which way does each one move? Does its electric potential energy increase or decrease?""",
        r"""Giữa hai bản trên slide 96, một proton và một electron được thả không vận tốc đầu. Mỗi hạt chuyển động về phía nào? Thế năng điện của nó tăng hay giảm?""",
        (r"""Proton: towards the negative plate (lower $V$); electron: towards the positive plate (higher $V$); $U$ decreases for both.""",
         r"""Proton: về phía bản âm ($V$ thấp hơn); electron: về phía bản dương ($V$ cao hơn); $U$ của cả hai đều giảm."""),
        r"""The proton feels $\vec F=e\vec E$, along $\vec E$, so it moves towards the negative plate, i.e. towards lower potential. The electron feels $\vec F=-e\vec E$, opposite to $\vec E$, so it moves towards the positive plate, i.e. towards higher potential. In both cases force and displacement point the same way, the field does positive work, so $\Delta U=-W<0$ and the kinetic energy grows. General rule: a free charge always moves so that its potential energy decreases.""",
        r"""Proton chịu lực $\vec F=e\vec E$, cùng chiều $\vec E$, nên chuyển động về phía bản âm, tức là về nơi điện thế thấp. Electron chịu lực $\vec F=-e\vec E$, ngược chiều $\vec E$, nên chuyển động về phía bản dương, tức là về nơi điện thế cao. Trong cả hai trường hợp lực và độ dời cùng chiều, điện trường sinh công dương, nên $\Delta U=-W<0$ và động năng tăng. Quy tắc chung: một điện tích tự do luôn chuyển động sao cho thế năng của nó giảm.""")]),

S(97, ("Work done by gravity and the change in potential energy", "Công của trọng lực và độ biến thiên thế năng"),
  r"""The ball falls from A (height $y_A$) to B (height $y_B$). Near the Earth the force is constant, $\vec F=-mg\hat j$, so the work is $W=\int_A^B\vec F\cdot d\vec r=-mg\int_{y_A}^{y_B}dy=-mg(y_B-y_A)=mgy_A-mgy_B$. With $U=mgy+U_0$ this reads $W=U_A-U_B=-\Delta U$: the work done by gravity equals minus the change of potential energy, and the constant $U_0$ (fixed by the reference level) cancels.

Two small corrections to the slide. The formula $\vec F_g=-m\vec g$ disagrees with the figure's $\vec F=m\vec g$: with $\vec g$ the downward acceleration vector, the right form is $\vec F_g=m\vec g=-mg\hat j$ (the minus sign belongs to the unit vector $\hat j$). And the line $mgh_A-mgh_B=-(U_A-U_B)$ has a sign slip: the correct chain is $mgh_A-mgh_B=U_A-U_B=-(U_B-U_A)=-\Delta U$. The boxed result $\Delta W=-\Delta U$ (here $\Delta W$ simply means the work $W$) is correct.""",
  r"""Quả bóng rơi từ A (độ cao $y_A$) xuống B (độ cao $y_B$). Gần mặt đất lực không đổi, $\vec F=-mg\hat j$, nên công là $W=\int_A^B\vec F\cdot d\vec r=-mg\int_{y_A}^{y_B}dy=-mg(y_B-y_A)=mgy_A-mgy_B$. Với $U=mgy+U_0$, ta có $W=U_A-U_B=-\Delta U$: công của trọng lực bằng trừ độ biến thiên thế năng, và hằng số $U_0$ (do mốc thế năng quyết định) triệt tiêu.

Hai chỗ cần sửa nhỏ trên slide. Công thức $\vec F_g=-m\vec g$ mâu thuẫn với $\vec F=m\vec g$ trên hình: nếu $\vec g$ là vectơ gia tốc hướng xuống thì dạng đúng là $\vec F_g=m\vec g=-mg\hat j$ (dấu trừ thuộc về vectơ đơn vị $\hat j$). Và dòng $mgh_A-mgh_B=-(U_A-U_B)$ bị nhầm dấu: chuỗi đúng là $mgh_A-mgh_B=U_A-U_B=-(U_B-U_A)=-\Delta U$. Kết quả đóng khung $\Delta W=-\Delta U$ (ở đây $\Delta W$ chỉ là công $W$) là đúng.""", 2,
  why=(r"""The rule $W=-\Delta U$ carries over unchanged to the electric force; the whole chapter is built on it.""",
       r"""Quy tắc $W=-\Delta U$ áp dụng nguyên vẹn cho lực điện; cả chương được xây dựng trên nó."""),
  ex=[E(r"""A $0.50$ kg ball falls from $y_A=12.0$ m to $y_B=4.0$ m ($g=9.8\ \mathrm{m/s^2}$). Find the work done by gravity and the change of gravitational potential energy.""",
        r"""Một quả bóng $0.50$ kg rơi từ $y_A=12.0$ m xuống $y_B=4.0$ m ($g=9.8\ \mathrm{m/s^2}$). Tính công của trọng lực và độ biến thiên thế năng hấp dẫn.""",
        r"""$W=+39.2$ J, $\Delta U=-39.2$ J""",
        r"""$W=mg(y_A-y_B)=(0.50)(9.8)(12.0-4.0)=39.2$ J, positive because force and displacement are both downward. Then $\Delta U=-W=-39.2$ J: the potential energy decreases.""",
        r"""$W=mg(y_A-y_B)=(0.50)(9.8)(12.0-4.0)=39.2$ J, dương vì lực và độ dời đều hướng xuống. Khi đó $\Delta U=-W=-39.2$ J: thế năng giảm.""",
        chk=["rel(0.50*9.8*(12.0-4.0), 39.2, 1e-3)"])]),

S(98, ("Path independence: gravity is a conservative force", "Không phụ thuộc đường đi: trọng lực là lực bảo toàn"),
  r"""Now the path from A to B is curved. Split it into small steps $d\vec s$; because $m\vec g$ is vertical, only the vertical part $dy$ of each step contributes: $dW=-mg\,dy$. Adding the steps gives $W_{AB}=mgh_A-mgh_B$, whatever the shape of the path. A force whose work depends only on the end points is called **conservative**; for such a force we can define a potential energy that depends only on position, and $W_{AB}=-(U_B-U_A)=-\Delta U$. Only differences $\Delta U$ have physical meaning: the zero of $U$ is our choice (the floor, the ground or, for charges, infinity).""",
  r"""Bây giờ đường đi từ A đến B là đường cong. Chia nó thành các bước nhỏ $d\vec s$; vì $m\vec g$ thẳng đứng nên chỉ phần thẳng đứng $dy$ của mỗi bước đóng góp: $dW=-mg\,dy$. Cộng các bước lại được $W_{AB}=mgh_A-mgh_B$, bất kể hình dạng đường đi. Lực có công chỉ phụ thuộc điểm đầu và điểm cuối gọi là **lực bảo toàn**; với lực như vậy ta định nghĩa được thế năng chỉ phụ thuộc vị trí, và $W_{AB}=-(U_B-U_A)=-\Delta U$. Chỉ hiệu $\Delta U$ có ý nghĩa vật lý: mốc $U=0$ là do ta chọn (sàn nhà, mặt đất, hoặc với điện tích là vô cùng).""", 3,
  why=(r"""For a conservative force we never integrate along the real curved path: we compute $-\Delta U$ from the two end points. The electric force will be treated the same way.""",
       r"""Với lực bảo toàn ta không bao giờ phải tích phân dọc đường cong thực: ta tính $-\Delta U$ từ hai điểm đầu cuối. Lực điện sẽ được xử lý đúng như vậy.""")),

S(99, ("Definition of a conservative force", "Định nghĩa lực bảo toàn"),
  r"""Formal definition (upper figure): a force is conservative if the work from 1 to 2 is the same along every path, $\int_{1,\,\text{A}}^{2}\vec F\cdot d\vec s=\int_{1,\,\text{B}}^{2}\vec F\cdot d\vec s$. Equivalent form (lower figure): go from 1 to 2 along A and come back along C, which is B travelled backwards. Reversing a path changes the sign of the work, so the total is $\int_A-\int_B=0$: **the work of a conservative force around any closed path is zero**, $\oint\vec F\cdot d\vec s=0$. Gravity, the spring force and the electrostatic Coulomb force are conservative; friction is not (it does negative work around every loop). This is why a charge carried around a loop in an electrostatic field and returned to its start gets no net work from the field.""",
  r"""Định nghĩa chính thức (hình trên): một lực là bảo toàn nếu công từ 1 đến 2 như nhau theo mọi đường đi, $\int_{1,\,\text{A}}^{2}\vec F\cdot d\vec s=\int_{1,\,\text{B}}^{2}\vec F\cdot d\vec s$. Dạng tương đương (hình dưới): đi từ 1 đến 2 theo A rồi quay về theo C, chính là B đi ngược lại. Đảo chiều đường đi thì công đổi dấu, nên tổng là $\int_A-\int_B=0$: **công của lực bảo toàn trên mọi đường cong kín bằng không**, $\oint\vec F\cdot d\vec s=0$. Trọng lực, lực đàn hồi lò xo và lực Coulomb tĩnh điện là lực bảo toàn; lực ma sát thì không (nó sinh công âm trên mọi vòng kín). Vì vậy một điện tích được mang đi một vòng trong điện trường tĩnh rồi trở về điểm xuất phát thì tổng công của điện trường lên nó bằng không.""", 3,
  why=(r"""The closed-loop form $\oint\vec E\cdot d\vec s=0$ is what allows us to define the electric potential at all; it will be contrasted later with induced electric fields (Faraday's law), where the loop integral is not zero.""",
       r"""Dạng vòng kín $\oint\vec E\cdot d\vec s=0$ chính là điều cho phép định nghĩa điện thế; sau này nó sẽ được đối chiếu với điện trường cảm ứng (định luật Faraday), nơi tích phân vòng khác không.""")),

S(100, ("Work done by the electric force along a path", "Công của lực điện dọc một đường đi"),
  r"""Now the electric case. A positive charge moves from 1 to 2 along path A near a negative charge. At each point the electric force $\vec F$ (blue) points towards the negative charge, while the small displacement $d\vec s$ (orange) is tangent to the path. Each step contributes $dW=\vec F\cdot d\vec s=F\,ds\cos\theta$, and the total work is the line integral $W=\int_1^2\vec F\cdot d\vec s$ along path A. Only the component of $\vec F$ along the path does work. Because the Coulomb force is conservative, we may replace path A by any easier path with the same end points.""",
  r"""Bây giờ đến trường hợp điện. Một điện tích dương đi từ 1 đến 2 theo đường A gần một điện tích âm. Tại mỗi điểm lực điện $\vec F$ (màu xanh) hướng về điện tích âm, còn độ dời nhỏ $d\vec s$ (màu cam) tiếp tuyến với đường đi. Mỗi bước đóng góp $dW=\vec F\cdot d\vec s=F\,ds\cos\theta$, và công toàn phần là tích phân đường $W=\int_1^2\vec F\cdot d\vec s$ dọc đường A. Chỉ thành phần của $\vec F$ dọc đường đi mới sinh công. Vì lực Coulomb là lực bảo toàn, ta được phép thay đường A bằng bất kỳ đường nào dễ tính hơn có cùng điểm đầu và điểm cuối.""", 2),

S(101, ("Definition of electric potential energy", "Định nghĩa thế năng điện"),
  r"""Definition of the potential energy: $dU=-dW=-\vec F\cdot d\vec r$ (the slide writes $\vec F d\vec r$; it is a dot product). Integrating from 1 to 2: $U_2-U_1=-\int_1^2\vec F\cdot d\vec s$. When the field does positive work, the potential energy goes down, exactly as for the falling ball. This formula defines only differences; to give $U$ a value at a point we must choose a reference point where $U=0$ (on the next slides: infinitely far away).""",
  r"""Định nghĩa thế năng: $dU=-dW=-\vec F\cdot d\vec r$ (slide viết $\vec F d\vec r$; đó là tích vô hướng). Tích phân từ 1 đến 2: $U_2-U_1=-\int_1^2\vec F\cdot d\vec s$. Khi điện trường sinh công dương thì thế năng giảm, giống hệt quả bóng rơi. Công thức này chỉ định nghĩa hiệu thế năng; muốn gán giá trị $U$ tại một điểm ta phải chọn một điểm mốc có $U=0$ (ở các slide sau: xa vô cùng).""", 3,
  why=(r"""Sign rule to memorise: $\Delta U=-W_{\text{field}}$. If the field does positive work, $U$ decreases and, with no other forces, $K$ increases by the same amount.""",
       r"""Quy tắc dấu cần thuộc: $\Delta U=-W_{\text{trường}}$. Nếu điện trường sinh công dương thì $U$ giảm và, khi không có lực nào khác, $K$ tăng đúng bằng lượng đó.""")),

S(102, ("Potential energy change for two point charges", "Độ biến thiên thế năng của hai điện tích điểm"),
  r"""Apply the definition to two point charges. $q_1$ is fixed; $q_2$ moves along the line from distance $r_1$ (point 1) to $r_2$ (point 2). The force is radial with component $F=kq_1q_2/r^2$, positive for repulsion and negative for attraction, so the calculation holds for any signs (the slide's "$\vec F\parallel d\vec r$" is the repulsive case drawn).
$$\Delta U=-\int_{r_1}^{r_2}\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r^2}\,dr=\frac{q_1q_2}{4\pi\varepsilon_0}\left(\frac1{r_2}-\frac1{r_1}\right),$$
using $\int r^{-2}dr=-1/r$. Check the sign: like charges moving apart ($r_2>r_1$) give $\Delta U<0$, because the repulsive force does positive work. The $-\Delta W$ in the box means minus the work of the Coulomb force.""",
  r"""Áp dụng định nghĩa cho hai điện tích điểm. $q_1$ đứng yên; $q_2$ di chuyển trên đường thẳng từ khoảng cách $r_1$ (điểm 1) đến $r_2$ (điểm 2). Lực hướng tâm với thành phần $F=kq_1q_2/r^2$, dương khi đẩy và âm khi hút, nên phép tính đúng với mọi dấu điện tích ("$\vec F\parallel d\vec r$" trên slide là trường hợp lực đẩy được vẽ).
$$\Delta U=-\int_{r_1}^{r_2}\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r^2}\,dr=\frac{q_1q_2}{4\pi\varepsilon_0}\left(\frac1{r_2}-\frac1{r_1}\right),$$
dùng $\int r^{-2}dr=-1/r$. Kiểm tra dấu: hai điện tích cùng dấu rời xa nhau ($r_2>r_1$) cho $\Delta U<0$, vì lực đẩy sinh công dương. Ký hiệu $-\Delta W$ trong khung nghĩa là trừ công của lực Coulomb.""", 2,
  ex=[E(r"""A charge $q_1=+3.0\ \mu\text{C}$ is fixed. A charge $q_2=+2.0\ \mu\text{C}$ is moved from $2.0$ cm to $6.0$ cm from it. Find the change in electric potential energy and the work done by the Coulomb force.""",
        r"""Điện tích $q_1=+3.0\ \mu\text{C}$ được giữ cố định. Điện tích $q_2=+2.0\ \mu\text{C}$ được dời từ khoảng cách $2.0$ cm đến $6.0$ cm. Tính độ biến thiên thế năng điện và công của lực Coulomb.""",
        r"""$\Delta U=-1.80$ J, $W=+1.80$ J""",
        r"""$\Delta U=kq_1q_2\left(\frac1{r_2}-\frac1{r_1}\right)=(8.99\times10^9)(3.0\times10^{-6})(2.0\times10^{-6})\left(\frac1{0.060}-\frac1{0.020}\right)=(5.39\times10^{-2})(16.7-50.0)=-1.80$ J. The Coulomb force does $W=-\Delta U=+1.80$ J: repelling charges moving apart, force and displacement in the same direction.""",
        r"""$\Delta U=kq_1q_2\left(\frac1{r_2}-\frac1{r_1}\right)=(8.99\times10^9)(3.0\times10^{-6})(2.0\times10^{-6})\left(\frac1{0.060}-\frac1{0.020}\right)=(5.39\times10^{-2})(16.7-50.0)=-1.80$ J. Lực Coulomb sinh công $W=-\Delta U=+1.80$ J: hai điện tích đẩy nhau rời xa nhau, lực và độ dời cùng chiều.""",
        chk=["rel(8.99e9*3.0e-6*2.0e-6*(1/0.060-1/0.020), -1.80, 1e-2)"])]),

S(103, ("Potential energy of two point charges, zero at infinity", "Thế năng của hai điện tích điểm, mốc ở vô cùng"),
  r"""Choose the reference $U=0$ at infinite separation: let $r_2\to\infty$ and call the remaining distance $r$. Then
$$U(r)=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r},$$
the energy of the pair. It is a scalar with a sign: like charges give $U>0$ for all $r$ (an external agent must do positive work to bring them together), unlike charges give $U<0$ (the pair is bound; work is needed to separate it). Classic mistakes: writing $r^2$ (that is the force, not the energy), dropping the signs of the charges, or giving the energy to one charge only: $U$ belongs to the pair.""",
  r"""Chọn mốc $U=0$ khi hai điện tích cách nhau vô cùng: cho $r_2\to\infty$ và gọi khoảng cách còn lại là $r$. Khi đó
$$U(r)=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r},$$
là thế năng của cặp điện tích. Đó là đại lượng vô hướng có dấu: hai điện tích cùng dấu cho $U>0$ với mọi $r$ (tác nhân bên ngoài phải sinh công dương để đưa chúng lại gần), hai điện tích trái dấu cho $U<0$ (cặp điện tích liên kết; phải tốn công để tách chúng ra). Lỗi kinh điển: viết $r^2$ (đó là lực, không phải năng lượng), bỏ dấu của điện tích, hoặc gán năng lượng cho một điện tích: $U$ thuộc về cả cặp.""", 3,
  why=(r"""$U=kq_1q_2/r$ is used in every energy problem with point charges: assembly energy, collisions, distance of closest approach.""",
       r"""$U=kq_1q_2/r$ được dùng trong mọi bài năng lượng với điện tích điểm: năng lượng lắp ráp hệ, va chạm, khoảng cách gần nhất."""),
  ex=[E(r"""In the Bohr model of hydrogen the electron is $r=5.29\times10^{-11}$ m from the proton. Find the electric potential energy of the pair, in joules and in electronvolts.""",
        r"""Trong mô hình Bohr của nguyên tử hydro, electron cách proton $r=5.29\times10^{-11}$ m. Tính thế năng điện của cặp, theo joule và theo electronvolt.""",
        r"""$U=-4.35\times10^{-18}\ \text{J}=-27.2$ eV""",
        r"""$U=k\frac{(+e)(-e)}{r}=-\frac{(8.99\times10^9)(1.60\times10^{-19})^2}{5.29\times10^{-11}}=-4.35\times10^{-18}$ J. Dividing by $e=1.60\times10^{-19}$ J/eV: $U=-27.2$ eV. Negative: the pair is bound.""",
        r"""$U=k\frac{(+e)(-e)}{r}=-\frac{(8.99\times10^9)(1.60\times10^{-19})^2}{5.29\times10^{-11}}=-4.35\times10^{-18}$ J. Chia cho $e=1.60\times10^{-19}$ J/eV: $U=-27.2$ eV. Giá trị âm: cặp điện tích liên kết.""",
        chk=["rel(-8.99e9*(1.60e-19)**2/5.29e-11, -4.35e-18, 1e-2)", "rel(-8.99e9*1.60e-19/5.29e-11, -27.2, 1e-2)"])]),

S(104, ("The sign of U and the energy landscape", "Dấu của U và bức tranh năng lượng"),
  r"""The same formula seen as an energy landscape. Like charges: $U>0$ and it decreases towards 0 as $r\to\infty$, so the lowest energy is reached when the charges are far apart; released, they fly apart, like the ball dropped from the top of the tower on the right, whose potential energy becomes kinetic energy. Unlike charges: $U<0$ and it decreases without limit as $r\to0$, so they pull together. A system left to itself always moves towards lower $U$. (The limit $U\to-\infty$ at $r=0$ holds only for ideal point charges; real particles have a size.)""",
  r"""Cùng công thức đó nhìn như một bức tranh năng lượng. Hai điện tích cùng dấu: $U>0$ và giảm dần về 0 khi $r\to\infty$, nên năng lượng thấp nhất đạt được khi chúng ở xa nhau; được thả ra, chúng bay xa nhau, giống quả bóng thả từ đỉnh tháp ở hình bên phải, thế năng biến thành động năng. Hai điện tích trái dấu: $U<0$ và giảm không giới hạn khi $r\to0$, nên chúng hút lại gần nhau. Một hệ tự do luôn chuyển động về phía $U$ thấp hơn. (Giới hạn $U\to-\infty$ tại $r=0$ chỉ đúng cho điện tích điểm lý tưởng; hạt thật có kích thước.)""", 2),

S(105, ("Conservation of mechanical energy", "Định luật bảo toàn cơ năng"),
  r"""If only electric (conservative) forces do work, the mechanical energy of the system is constant: $E=K+U=\text{const}$, or $\Delta K+\Delta U=0$. Method: write $K_i+U_i=K_f+U_f$, compute each $U$ with $kq_1q_2/r$ (or, from slide 111 on, $qV$), and solve for the unknown. If an external agent also does work, use $\Delta K+\Delta U=W_{\text{ext}}$. When two free particles push each other apart, also use conservation of momentum to share the kinetic energy between them.""",
  r"""Nếu chỉ có lực điện (lực bảo toàn) sinh công thì cơ năng của hệ không đổi: $E=K+U=\text{const}$, hay $\Delta K+\Delta U=0$. Phương pháp: viết $K_i+U_i=K_f+U_f$, tính từng $U$ bằng $kq_1q_2/r$ (hoặc, từ slide 111 trở đi, bằng $qV$), rồi giải tìm ẩn. Nếu còn tác nhân bên ngoài sinh công thì dùng $\Delta K+\Delta U=W_{\text{ngoài}}$. Khi hai hạt tự do đẩy nhau ra xa, dùng thêm bảo toàn động lượng để chia động năng giữa hai hạt.""", 3,
  why=(r"""Speed after release, distance of closest approach, speed gained across a potential difference: these energy questions appear in nearly every midterm.""",
       r"""Vận tốc sau khi thả, khoảng cách gần nhất, vận tốc thu được khi đi qua một hiệu điện thế: các câu hỏi năng lượng này có mặt trong hầu hết đề giữa kỳ."""),
  ex=[E(r"""Two protons are released from rest $1.0$ nm apart. Find the speed of each proton when they are very far apart ($m_p=1.67\times10^{-27}$ kg).""",
        r"""Hai proton được thả không vận tốc đầu khi cách nhau $1.0$ nm. Tính tốc độ của mỗi proton khi chúng đã ở rất xa nhau ($m_p=1.67\times10^{-27}$ kg).""",
        (r"""$v=1.17\times10^{4}$ m/s each""", r"""$v=1.17\times10^{4}$ m/s mỗi proton"""),
        r"""Initial energy: $K_i=0$, $U_i=\frac{ke^2}{r}=\frac{(8.99\times10^9)(1.60\times10^{-19})^2}{1.0\times10^{-9}}=2.30\times10^{-19}$ J. Final: $U_f=0$. Momentum conservation with equal masses gives equal speeds, so each proton gets half: $\tfrac12m_pv^2=\tfrac12U_i$, hence $v=\sqrt{U_i/m_p}=\sqrt{2.30\times10^{-19}/1.67\times10^{-27}}=1.17\times10^4$ m/s.""",
        r"""Năng lượng ban đầu: $K_i=0$, $U_i=\frac{ke^2}{r}=\frac{(8.99\times10^9)(1.60\times10^{-19})^2}{1.0\times10^{-9}}=2.30\times10^{-19}$ J. Lúc cuối: $U_f=0$. Bảo toàn động lượng với hai khối lượng bằng nhau cho tốc độ bằng nhau, nên mỗi proton nhận một nửa: $\tfrac12m_pv^2=\tfrac12U_i$, suy ra $v=\sqrt{U_i/m_p}=\sqrt{2.30\times10^{-19}/1.67\times10^{-27}}=1.17\times10^4$ m/s.""",
        chk="rel(sqrt(8.99e9*(1.60e-19)**2/1.0e-9/1.67e-27), 1.17e4, 1e-2)"),
      E(r"""(cf. Halliday ch. 24, problem 53; Homework session 3, Q7; new numbers.) Two small spheres, $m_A=4.0$ g and $m_B=12$ g, each carry $+4.0\ \mu\text{C}$ and are held $0.80$ m apart by a string. The string is cut. Find (a) the initial electric potential energy, (b) the speed of each sphere long after the cut.""",
        r"""(Tham khảo Halliday ch. 24, bài 53; Bài tập buổi 3, câu 7; số liệu mới.) Hai quả cầu nhỏ, $m_A=4.0$ g và $m_B=12$ g, mỗi quả mang $+4.0\ \mu\text{C}$, được giữ cách nhau $0.80$ m bằng một sợi dây. Cắt dây. Tính (a) thế năng điện ban đầu, (b) tốc độ mỗi quả cầu một thời gian dài sau khi cắt dây.""",
        r"""(a) $U=0.180$ J; (b) $v_A=8.21$ m/s, $v_B=2.74$ m/s""",
        r"""(a) $U=\frac{kq^2}{d}=\frac{(8.99\times10^9)(4.0\times10^{-6})^2}{0.80}=0.180$ J.

(b) Momentum (zero at the start): $m_Av_A=m_Bv_B$, so $v_A=3v_B$. Energy: $\tfrac12(0.0040)(3v_B)^2+\tfrac12(0.012)v_B^2=0.180$, i.e. $0.024\,v_B^2=0.180$, so $v_B=2.74$ m/s and $v_A=8.21$ m/s. The lighter sphere gets the larger share of the energy.""",
        r"""(a) $U=\frac{kq^2}{d}=\frac{(8.99\times10^9)(4.0\times10^{-6})^2}{0.80}=0.180$ J.

(b) Động lượng (ban đầu bằng 0): $m_Av_A=m_Bv_B$, nên $v_A=3v_B$. Năng lượng: $\tfrac12(0.0040)(3v_B)^2+\tfrac12(0.012)v_B^2=0.180$, tức $0.024\,v_B^2=0.180$, nên $v_B=2.74$ m/s và $v_A=8.21$ m/s. Quả cầu nhẹ hơn nhận phần năng lượng lớn hơn.""",
        chk=["rel(8.99e9*(4.0e-6)**2/0.80, 0.180, 1e-2)",
             "rel(sqrt(8.99e9*(4.0e-6)**2/0.80/(0.5*0.0040*9 + 0.5*0.012)), 2.74, 1e-2)",
             "rel(3*sqrt(8.99e9*(4.0e-6)**2/0.80/(0.5*0.0040*9 + 0.5*0.012)), 8.21, 1e-2)"])]),

S(106, ("Equipotential surfaces in a uniform field", "Mặt đẳng thế trong điện trường đều"),
  r"""(We use $V$, the potential energy per unit charge, a little before its formal definition on slide 111.) In a uniform field $\vec E$, moving from A to B along $\vec s$ at angle $\theta$ to the field gives $V_B-V_A=-\vec E\cdot\vec s=-Es\cos\theta=-Ed$, where $d$ is the distance travelled along the field. B and C lie on the same line perpendicular to $\vec E$, so $V_B=V_C$, and both are lower than $V_A$. All points of a plane perpendicular to a uniform field have the same potential: such a surface is an **equipotential surface**.

Note: the slide text says "Points A and C are at the same potential"; the figure correctly says **B and C**. A and C are a distance $d$ apart along the field, so $V_C=V_A-Ed$. Properties to remember: no work is done moving a charge along an equipotential; field lines cross equipotentials at right angles; $\vec E$ points towards lower $V$.""",
  r"""(Ta dùng $V$, thế năng trên một đơn vị điện tích, sớm hơn một chút so với định nghĩa chính thức ở slide 111.) Trong điện trường đều $\vec E$, đi từ A đến B theo $\vec s$ hợp với điện trường góc $\theta$ cho $V_B-V_A=-\vec E\cdot\vec s=-Es\cos\theta=-Ed$, với $d$ là quãng đường đi dọc theo điện trường. B và C nằm trên cùng một đường vuông góc với $\vec E$, nên $V_B=V_C$, và cả hai đều thấp hơn $V_A$. Mọi điểm trên một mặt phẳng vuông góc với điện trường đều có cùng điện thế: mặt như vậy gọi là **mặt đẳng thế**.

Lưu ý: chữ trên slide viết "Points A and C are at the same potential"; hình vẽ ghi đúng là **B và C**. A và C cách nhau $d$ dọc theo điện trường, nên $V_C=V_A-Ed$. Các tính chất cần nhớ: dịch chuyển điện tích dọc một mặt đẳng thế không tốn công; đường sức cắt mặt đẳng thế theo góc vuông; $\vec E$ hướng về phía $V$ giảm.""", 3,
  why=(r"""Equipotentials give the fastest answers to "how much work along this path?" (zero along an equipotential) and to field-direction questions drawn from potential maps.""",
       r"""Mặt đẳng thế cho câu trả lời nhanh nhất cho câu hỏi "công dọc đường này là bao nhiêu?" (bằng 0 dọc mặt đẳng thế) và các câu hỏi về hướng điện trường từ bản đồ điện thế."""),
  ex=[E(r"""In the figure of slide 106 let $E=250$ V/m, $s=0.40$ m and $\theta=30^\circ$. Find $V_B-V_A$ and $V_C-V_B$. An electron is moved from A to B: what is the change of its potential energy?""",
        r"""Trong hình slide 106 cho $E=250$ V/m, $s=0.40$ m và $\theta=30^\circ$. Tính $V_B-V_A$ và $V_C-V_B$. Một electron được dời từ A đến B: thế năng của nó biến thiên bao nhiêu?""",
        r"""$V_B-V_A=-86.6$ V, $V_C-V_B=0$, $\Delta U=+1.39\times10^{-17}$ J""",
        r"""$V_B-V_A=-Es\cos\theta=-(250)(0.40)\cos30^\circ=-86.6$ V. B and C are on the same equipotential, so $V_C-V_B=0$. For the electron $\Delta U=q\Delta V=(-1.60\times10^{-19})(-86.6)=+1.39\times10^{-17}$ J: moving a negative charge to lower potential raises its energy.""",
        r"""$V_B-V_A=-Es\cos\theta=-(250)(0.40)\cos30^\circ=-86.6$ V. B và C nằm trên cùng một mặt đẳng thế nên $V_C-V_B=0$. Với electron $\Delta U=q\Delta V=(-1.60\times10^{-19})(-86.6)=+1.39\times10^{-17}$ J: đưa điện tích âm về nơi điện thế thấp hơn làm thế năng của nó tăng.""",
        chk=["rel(-250*0.40*cos(30*pi/180), -86.6, 1e-2)", "rel(-1.60e-19*(-250*0.40*cos(30*pi/180)), 1.39e-17, 1e-2)"])]),

S(107, ("Calculating the potential from the field", "Tính điện thế từ điện trường"),
  r"""Follow the slide line by line. The work of the field on a test charge is $dW=\vec F\cdot d\vec s=q_0\vec E\cdot d\vec s$, so $W=q_0\int_i^f\vec E\cdot d\vec s$. Since $\Delta U=-W$ and $\Delta V=\Delta U/q_0$:
$$V_f-V_i=-\int_i^f\vec E\cdot d\vec s.$$
With the reference $V_i=0$ this gives $V$ itself. For a uniform field along the path, $\vec E\cdot d\vec s=E\,ds$ and $\Delta V=-E\,\Delta x$. The lower figure shows the meaning of the minus sign: walking along $\vec E$, the potential falls; **$\vec E$ points from higher to lower potential**. Units: $\mathrm{V/m}=\mathrm{N/C}$.""",
  r"""Đi theo slide từng dòng. Công của điện trường lên điện tích thử là $dW=\vec F\cdot d\vec s=q_0\vec E\cdot d\vec s$, nên $W=q_0\int_i^f\vec E\cdot d\vec s$. Vì $\Delta U=-W$ và $\Delta V=\Delta U/q_0$:
$$V_f-V_i=-\int_i^f\vec E\cdot d\vec s.$$
Chọn mốc $V_i=0$ thì được chính $V$. Với điện trường đều dọc theo đường đi, $\vec E\cdot d\vec s=E\,ds$ và $\Delta V=-E\,\Delta x$. Hình dưới cho thấy ý nghĩa của dấu trừ: đi dọc theo $\vec E$ thì điện thế giảm; **$\vec E$ hướng từ nơi điện thế cao về nơi điện thế thấp**. Đơn vị: $\mathrm{V/m}=\mathrm{N/C}$.""", 3,
  why=(r"""This is the way to get $V$ when $\vec E$ is known (for example from Gauss's law: spheres, shells, cylinders); the uniform-field result $\Delta V=-Ed$ is used again for capacitors.""",
       r"""Đây là cách tìm $V$ khi đã biết $\vec E$ (chẳng hạn từ định luật Gauss: quả cầu, vỏ cầu, hình trụ); kết quả điện trường đều $\Delta V=-Ed$ sẽ dùng lại cho tụ điện."""),
  ex=[E(r"""(cf. Halliday ch. 24, problem 7; Homework session 3, Q1; new numbers.) In a region $E_y=E_z=0$ and $E_x=(5.0\ \mathrm{V/m^2})\,x$. Point A is on the $y$ axis at $y=2.0$ m, point B on the $x$ axis at $x=3.0$ m. Find $V_B-V_A$.""",
        r"""(Tham khảo Halliday ch. 24, bài 7; Bài tập buổi 3, câu 1; số liệu mới.) Trong một vùng không gian $E_y=E_z=0$ và $E_x=(5.0\ \mathrm{V/m^2})\,x$. Điểm A nằm trên trục $y$ tại $y=2.0$ m, điểm B nằm trên trục $x$ tại $x=3.0$ m. Tính $V_B-V_A$.""",
        r"""$V_B-V_A=-22.5$ V""",
        r"""The field is conservative, so choose an easy path: A to the origin along $y$ ($\vec E\perp d\vec s$ there, since $E_y=0$: no change), then the origin to B along $x$. $V_B-V_A=-\int_0^{3.0}5.0\,x\,dx=-\tfrac{5.0}{2}(3.0)^2=-22.5$ V.""",
        r"""Điện trường là trường thế nên chọn đường đi dễ: từ A về gốc tọa độ dọc trục $y$ (ở đó $\vec E\perp d\vec s$ vì $E_y=0$: điện thế không đổi), rồi từ gốc đến B dọc trục $x$. $V_B-V_A=-\int_0^{3.0}5.0\,x\,dx=-\tfrac{5.0}{2}(3.0)^2=-22.5$ V.""",
        chk="same(-integrate(5*x, (x, 0, 3)), Rational(-45, 2))"),
      E(r"""A proton is released from rest in a uniform field $E=1500$ N/C. After it has moved $4.0$ cm, what potential difference has it crossed, and what is its speed ($m_p=1.67\times10^{-27}$ kg)?""",
        r"""Một proton được thả không vận tốc đầu trong điện trường đều $E=1500$ N/C. Sau khi đi được $4.0$ cm, nó đã đi qua một hiệu điện thế bằng bao nhiêu, và tốc độ của nó là bao nhiêu ($m_p=1.67\times10^{-27}$ kg)?""",
        r"""$\Delta V=-60$ V, $v=1.07\times10^5$ m/s""",
        r"""The proton moves along $\vec E$: $\Delta V=-E\Delta x=-(1500)(0.040)=-60$ V. Energy: $K=-q\Delta V=(1.60\times10^{-19})(60)=9.6\times10^{-18}$ J $=60$ eV. Speed: $v=\sqrt{2K/m_p}=\sqrt{2(9.6\times10^{-18})/1.67\times10^{-27}}=1.07\times10^5$ m/s.""",
        r"""Proton chuyển động dọc theo $\vec E$: $\Delta V=-E\Delta x=-(1500)(0.040)=-60$ V. Năng lượng: $K=-q\Delta V=(1.60\times10^{-19})(60)=9.6\times10^{-18}$ J $=60$ eV. Tốc độ: $v=\sqrt{2K/m_p}=\sqrt{2(9.6\times10^{-18})/1.67\times10^{-27}}=1.07\times10^5$ m/s.""",
        chk=["close(-1500*0.040, -60)", "rel(sqrt(2*1.60e-19*60/1.67e-27), 1.07e5, 1e-2)"])]),

S(108, ("Example 4.1: the question", "Ví dụ 4.1: đề bài"),
  r"""Read the problem with the class (Halliday Sample Problem, Fig. 24-8). (a) Points $i$ and $f$ lie on the same field line, a distance $d$ apart; the test charge moves straight along the field. (b) The charge goes $i\to c\to f$: first perpendicular to the field, then along a line at $45^\circ$. Ask: will (b) give a different $V_f-V_i$ from (a)? Hint: use $V_f-V_i=-\int\vec E\cdot d\vec s$ and look for the segment where $\vec E\cdot d\vec s=0$.""",
  r"""Cùng lớp đọc đề bài (bài mẫu của Halliday, hình 24-8). (a) Hai điểm $i$ và $f$ nằm trên cùng một đường sức, cách nhau $d$; điện tích thử đi thẳng dọc theo điện trường. (b) Điện tích đi $i\to c\to f$: trước tiên vuông góc với điện trường, sau đó theo đường hợp góc $45^\circ$. Hỏi lớp: (b) có cho $V_f-V_i$ khác (a) không? Gợi ý: dùng $V_f-V_i=-\int\vec E\cdot d\vec s$ và tìm đoạn đường có $\vec E\cdot d\vec s=0$.""", 2),

S(109, ("Example 4.1: the solution", "Ví dụ 4.1: lời giải"),
  r"""(a) $\vec E\parallel d\vec s$, so $V_f-V_i=-E\int ds=-Ed$: $f$ is at lower potential because we moved along the field.

(b) On $ic$, $\vec E\perp d\vec s$, so $V_c-V_i=0$ ($ic$ lies on an equipotential). On $cf$, the angle between $\vec E$ and $d\vec s$ is $45^\circ$ and the length of $cf$ is $d/\cos45^\circ$: $V_f-V_c=-E\cos45^\circ\cdot\frac{d}{\cos45^\circ}=-Ed$. Same answer as (a), as it must be: the potential difference does not depend on the path. Remark: in (b) the work on $q_0$ is done entirely on segment $cf$.""",
  r"""(a) $\vec E\parallel d\vec s$, nên $V_f-V_i=-E\int ds=-Ed$: $f$ có điện thế thấp hơn vì ta đi dọc theo điện trường.

(b) Trên đoạn $ic$, $\vec E\perp d\vec s$, nên $V_c-V_i=0$ ($ic$ nằm trên một mặt đẳng thế). Trên đoạn $cf$, góc giữa $\vec E$ và $d\vec s$ là $45^\circ$ và độ dài $cf$ là $d/\cos45^\circ$: $V_f-V_c=-E\cos45^\circ\cdot\frac{d}{\cos45^\circ}=-Ed$. Cùng kết quả với (a), đúng như phải thế: hiệu điện thế không phụ thuộc đường đi. Nhận xét: trong (b) toàn bộ công lên $q_0$ được thực hiện trên đoạn $cf$.""", 3,
  why=(r"""The example shows the working method: choose a path made of pieces parallel and perpendicular to $\vec E$; perpendicular pieces contribute nothing.""",
       r"""Ví dụ cho thấy cách làm: chọn đường đi gồm các đoạn song song và vuông góc với $\vec E$; các đoạn vuông góc không đóng góp gì.""")),

S(110, ("Potential energy of a system of three charges", "Thế năng của hệ ba điện tích"),
  r"""Note: the slide's title says "Potential due to a charged particle", but its content is the **potential energy of a system** of charges (section 4.5, slides 123–124). Assemble the system by bringing the charges one at a time from infinity. The first charge $q_1$ costs nothing (there is no field yet): $U=0$. Bringing $q_2$ costs $kq_1q_2/r_{12}$. Bringing $q_3$ costs $kq_1q_3/r_{13}+kq_2q_3/r_{23}$. Total:
$$U=\frac{1}{4\pi\varepsilon_0}\left[\frac{q_1q_2}{r_{12}}+\frac{q_1q_3}{r_{13}}+\frac{q_2q_3}{r_{23}}\right],$$
one term per pair. Typical mistakes: counting each pair twice, or using $r^2$.""",
  r"""Lưu ý: tiêu đề slide ghi "Potential due to a charged particle" (điện thế của một hạt mang điện), nhưng nội dung là **thế năng của một hệ** điện tích (mục 4.5, slide 123–124). Lắp ráp hệ bằng cách đưa từng điện tích từ vô cùng đến. Điện tích đầu tiên $q_1$ không tốn công (chưa có điện trường): $U=0$. Đưa $q_2$ đến tốn $kq_1q_2/r_{12}$. Đưa $q_3$ đến tốn $kq_1q_3/r_{13}+kq_2q_3/r_{23}$. Tổng cộng:
$$U=\frac{1}{4\pi\varepsilon_0}\left[\frac{q_1q_2}{r_{12}}+\frac{q_1q_3}{r_{13}}+\frac{q_2q_3}{r_{23}}\right],$$
mỗi cặp một số hạng. Lỗi thường gặp: tính mỗi cặp hai lần, hoặc dùng $r^2$.""", 3,
  why=(r"""Energy of an arrangement of charges (triangle, square) is a standard midterm question; the answer is always the sum over pairs.""",
       r"""Năng lượng của một cấu hình điện tích (tam giác, hình vuông) là câu hỏi chuẩn của đề giữa kỳ; đáp án luôn là tổng theo các cặp."""),
  ex=[E(r"""Charges $q_1=+2.0\ \mu\text{C}$ at the origin, $q_2=-3.0\ \mu\text{C}$ at $(3.0\ \text{cm},0)$ and $q_3=+4.0\ \mu\text{C}$ at $(0,4.0\ \text{cm})$. Find the electric potential energy of the system (zero at infinite separation).""",
        r"""Các điện tích $q_1=+2.0\ \mu\text{C}$ tại gốc tọa độ, $q_2=-3.0\ \mu\text{C}$ tại $(3.0\ \text{cm},0)$ và $q_3=+4.0\ \mu\text{C}$ tại $(0,4.0\ \text{cm})$. Tính thế năng điện của hệ (mốc khi các điện tích ở xa nhau vô cùng).""",
        r"""$U=-2.16$ J""",
        r"""Distances: $r_{12}=0.030$ m, $r_{13}=0.040$ m, $r_{23}=0.050$ m (a 3-4-5 triangle). $U=k\left[\frac{q_1q_2}{r_{12}}+\frac{q_1q_3}{r_{13}}+\frac{q_2q_3}{r_{23}}\right]=(8.99\times10^9)(10^{-12})\left[\frac{(2)(-3)}{0.030}+\frac{(2)(4)}{0.040}+\frac{(-3)(4)}{0.050}\right]=(8.99\times10^{-3})(-200+200-240)=-2.16$ J.""",
        r"""Khoảng cách: $r_{12}=0.030$ m, $r_{13}=0.040$ m, $r_{23}=0.050$ m (tam giác 3-4-5). $U=k\left[\frac{q_1q_2}{r_{12}}+\frac{q_1q_3}{r_{13}}+\frac{q_2q_3}{r_{23}}\right]=(8.99\times10^9)(10^{-12})\left[\frac{(2)(-3)}{0.030}+\frac{(2)(4)}{0.040}+\frac{(-3)(4)}{0.050}\right]=(8.99\times10^{-3})(-200+200-240)=-2.16$ J.""",
        chk="rel(8.99e9*1e-12*(2*(-3)/0.030 + 2*4/0.040 + (-3)*4/0.050), -2.16, 1e-2)")]),

S(111, ("Electric potential of a point charge", "Điện thế của điện tích điểm"),
  r"""A source charge $Q$ and a test charge $q_0$ at P: $U=\frac{1}{4\pi\varepsilon_0}\frac{Qq_0}{r}$. Another test charge $q_0^*$ at the same point gives a proportional $U$. So the ratio $U/q_0$ depends only on the source and on the position: that ratio is the **electric potential**,
$$V(r)=\frac{U(r)}{q_0}=\frac{1}{4\pi\varepsilon_0}\frac{Q}{r},\qquad V(\infty)=0.$$
Likewise $\Delta V=\Delta U/q_0$. Unit: $\mathrm{J/C}=\mathrm{V}$ (volt). $V$ is a scalar with the sign of $Q$ and falls as $1/r$, not $1/r^2$. Keep the two ideas apart: $V$ is a property of a point in space, created by the source; $U=q_0V$ is the energy of a particular charge placed there.""",
  r"""Điện tích nguồn $Q$ và điện tích thử $q_0$ tại P: $U=\frac{1}{4\pi\varepsilon_0}\frac{Qq_0}{r}$. Một điện tích thử khác $q_0^*$ tại cùng điểm cho $U$ tỉ lệ tương ứng. Vậy tỉ số $U/q_0$ chỉ phụ thuộc nguồn và vị trí: tỉ số đó là **điện thế**,
$$V(r)=\frac{U(r)}{q_0}=\frac{1}{4\pi\varepsilon_0}\frac{Q}{r},\qquad V(\infty)=0.$$
Tương tự $\Delta V=\Delta U/q_0$. Đơn vị: $\mathrm{J/C}=\mathrm{V}$ (vôn). $V$ là đại lượng vô hướng mang dấu của $Q$ và giảm theo $1/r$, không phải $1/r^2$. Cần tách bạch hai ý: $V$ là tính chất của một điểm trong không gian, do nguồn tạo ra; $U=q_0V$ là năng lượng của một điện tích cụ thể đặt tại đó.""", 3,
  why=(r"""$V=kQ/r$ with its sign, plus superposition, answers most potential questions; $U=qV$ and $W=-q\Delta V$ convert potentials into energies and work.""",
       r"""$V=kQ/r$ kèm dấu, cộng với nguyên lý chồng chất, trả lời được hầu hết câu hỏi về điện thế; $U=qV$ và $W=-q\Delta V$ chuyển điện thế thành năng lượng và công."""),
  ex=[E(r"""A point charge $q=+4.0$ nC is fixed. (a) Find $V$ at $15$ cm from it. (b) What is the potential energy of an electron placed there? (c) How much work must an external agent do to bring a $+2.0$ nC charge from rest at infinity to rest at that point?""",
        r"""Một điện tích điểm $q=+4.0$ nC được giữ cố định. (a) Tính $V$ tại điểm cách nó $15$ cm. (b) Thế năng của một electron đặt tại đó là bao nhiêu? (c) Tác nhân bên ngoài phải sinh công bao nhiêu để đưa một điện tích $+2.0$ nC từ vô cùng (đứng yên) đến điểm đó (đứng yên)?""",
        r"""(a) $240$ V; (b) $-3.84\times10^{-17}$ J; (c) $4.79\times10^{-7}$ J""",
        r"""(a) $V=\frac{kq}{r}=\frac{(8.99\times10^9)(4.0\times10^{-9})}{0.15}=240$ V.

(b) $U=qV=(-1.60\times10^{-19})(240)=-3.84\times10^{-17}$ J.

(c) No change of kinetic energy, so $W_{\text{ext}}=\Delta U=q'(V-0)=(2.0\times10^{-9})(240)=4.79\times10^{-7}$ J (positive: like charges repel).""",
        r"""(a) $V=\frac{kq}{r}=\frac{(8.99\times10^9)(4.0\times10^{-9})}{0.15}=240$ V.

(b) $U=qV=(-1.60\times10^{-19})(240)=-3.84\times10^{-17}$ J.

(c) Động năng không đổi, nên $W_{\text{ngoài}}=\Delta U=q'(V-0)=(2.0\times10^{-9})(240)=4.79\times10^{-7}$ J (dương: hai điện tích cùng dấu đẩy nhau).""",
        chk=["rel(8.99e9*4.0e-9/0.15, 240, 1e-2)", "rel(-1.60e-19*8.99e9*4.0e-9/0.15, -3.84e-17, 1e-2)", "rel(2.0e-9*8.99e9*4.0e-9/0.15, 4.79e-7, 1e-2)"])]),

S(112, ("The 1/r potential of a positive charge and U = q0V", "Điện thế 1/r của điện tích dương và U = q0V"),
  r"""The graph: $V(r)$ of a positive charge $+q$ falls as $1/r$, very high close to the charge and tending to zero far away; since $r_A<r_B$, $V_A>V_B$. For a positive test charge $U=q_0V$ has the same shape. Released at the marked point, $+q_0$ slides "downhill" along the red arrow, away from $+q$: repulsion, seen as rolling down the potential hill. The kinetic energy gained between two points is $q_0(V_{\text{start}}-V_{\text{end}})$.""",
  r"""Đồ thị: $V(r)$ của điện tích dương $+q$ giảm theo $1/r$, rất cao khi ở gần điện tích và tiến về 0 ở xa; vì $r_A<r_B$ nên $V_A>V_B$. Với điện tích thử dương, $U=q_0V$ có cùng dạng. Thả tại điểm đánh dấu, $+q_0$ trượt "xuống dốc" theo mũi tên đỏ, ra xa $+q$: lực đẩy, được nhìn như lăn xuống đồi điện thế. Động năng thu được giữa hai điểm là $q_0(V_{\text{đầu}}-V_{\text{cuối}})$.""", 2),

S(113, ("A negative charge climbs the potential hill", "Điện tích âm leo lên đồi điện thế"),
  r"""Same $V(r)$, but now the test charge is $-q_0$ (here $q_0$ is the magnitude), so $U=-q_0V$: the energy curve is the potential curve turned upside down. The green arrow shows the negative charge moving towards A, to **higher** potential ("uphill"), while its potential energy decreases: it is attracted by $+q$. Rule: free positive charges move towards lower $V$, free negative charges towards higher $V$; in both cases $U$ decreases. Always put the sign of the charge into $U=qV$.""",
  r"""Vẫn là $V(r)$ đó, nhưng giờ điện tích thử là $-q_0$ (ở đây $q_0$ là độ lớn), nên $U=-q_0V$: đường thế năng là đường điện thế lật ngược. Mũi tên xanh lá cho thấy điện tích âm chuyển động về phía A, đến nơi điện thế **cao hơn** ("lên dốc"), trong khi thế năng của nó giảm: nó bị $+q$ hút. Quy tắc: điện tích dương tự do chuyển động về phía $V$ thấp, điện tích âm tự do về phía $V$ cao; trong cả hai trường hợp $U$ đều giảm. Luôn đưa dấu của điện tích vào $U=qV$.""", 2,
  ex=[E(r"""An electron is moved from A, $1.0$ cm from a fixed charge $+1.0$ nC, to B, $3.0$ cm from it. Find $V_B-V_A$ and the change of the electron's potential energy. If it starts and ends at rest, who does the work, and how much?""",
        r"""Một electron được dời từ A, cách điện tích cố định $+1.0$ nC một khoảng $1.0$ cm, đến B cách nó $3.0$ cm. Tính $V_B-V_A$ và độ biến thiên thế năng của electron. Nếu electron đứng yên lúc đầu và lúc cuối, ai sinh công và bao nhiêu?""",
        (r"""$V_B-V_A=-599$ V, $\Delta U=+9.59\times10^{-17}$ J, done by an external agent""",
         r"""$V_B-V_A=-599$ V, $\Delta U=+9.59\times10^{-17}$ J, do tác nhân bên ngoài thực hiện"""),
        r"""$V_B-V_A=kq\left(\frac1{r_B}-\frac1{r_A}\right)=(8.99\times10^9)(1.0\times10^{-9})\left(\frac1{0.030}-\frac1{0.010}\right)=-599$ V. $\Delta U=q\Delta V=(-1.60\times10^{-19})(-599)=+9.59\times10^{-17}$ J. The electron is pulled away from the positive charge against the attraction, so an external agent must do $W_{\text{ext}}=\Delta U=9.59\times10^{-17}$ J; the field does $-9.59\times10^{-17}$ J.""",
        r"""$V_B-V_A=kq\left(\frac1{r_B}-\frac1{r_A}\right)=(8.99\times10^9)(1.0\times10^{-9})\left(\frac1{0.030}-\frac1{0.010}\right)=-599$ V. $\Delta U=q\Delta V=(-1.60\times10^{-19})(-599)=+9.59\times10^{-17}$ J. Electron bị kéo ra xa điện tích dương, ngược với lực hút, nên tác nhân bên ngoài phải sinh công $W_{\text{ngoài}}=\Delta U=9.59\times10^{-17}$ J; điện trường sinh công $-9.59\times10^{-17}$ J.""",
        chk=["rel(8.99e9*1.0e-9*(1/0.030-1/0.010), -599, 1e-2)", "rel(-1.60e-19*8.99e9*1.0e-9*(1/0.030-1/0.010), 9.59e-17, 1e-2)"])]),

S(114, ("Superposition: potential of a group of charges", "Chồng chất: điện thế của một nhóm điện tích"),
  r"""Potentials add like numbers: $V=V_1+V_2+\dots+V_N=\frac{1}{4\pi\varepsilon_0}\sum_{i=1}^N\frac{q_i}{r_i}$, where $r_i$ is the distance from charge $i$ to the point P. Each term carries the sign of its charge; there are no components and no angles. Compare with the field, where the same problem needs vector addition. Two consequences: $V$ can be zero where $\vec E$ is not, and $\vec E$ can be zero where $V$ is not.""",
  r"""Điện thế cộng như các con số: $V=V_1+V_2+\dots+V_N=\frac{1}{4\pi\varepsilon_0}\sum_{i=1}^N\frac{q_i}{r_i}$, với $r_i$ là khoảng cách từ điện tích thứ $i$ đến điểm P. Mỗi số hạng mang dấu của điện tích tương ứng; không có thành phần, không có góc. So sánh với điện trường, nơi cùng bài toán cần cộng vectơ. Hai hệ quả: $V$ có thể bằng 0 ở nơi $\vec E$ khác 0, và $\vec E$ có thể bằng 0 ở nơi $V$ khác 0.""", 3,
  why=(r"""This is the easiest marks in the chapter, lost only by dropping signs or by trying to add potentials as vectors.""",
       r"""Đây là phần điểm dễ nhất của chương, chỉ mất khi bỏ dấu hoặc cố cộng điện thế như vectơ."""),
  ex=[E(r"""A charge $q_1=+6.0$ nC is at $x=0$ and $q_2=-2.0$ nC at $x=0.40$ m. At which points of the $x$ axis (at finite distance) is $V=0$?""",
        r"""Điện tích $q_1=+6.0$ nC đặt tại $x=0$ và $q_2=-2.0$ nC tại $x=0.40$ m. Tại những điểm nào trên trục $x$ (ở khoảng cách hữu hạn) thì $V=0$?""",
        (r"""$x=0.30$ m and $x=0.60$ m""", r"""$x=0.30$ m và $x=0.60$ m"""),
        r"""$V=0$ requires $\frac{6.0}{|x|}=\frac{2.0}{|x-0.40|}$. Between the charges: $\frac{6.0}{x}=\frac{2.0}{0.40-x}$ gives $2.4=8.0x$, $x=0.30$ m. To the right of $q_2$: $\frac{6.0}{x}=\frac{2.0}{x-0.40}$ gives $4.0x=2.4$, $x=0.60$ m. To the left of $q_1$ the point is always closer to the larger charge, so no zero there. At $x=0.30$ m the field is not zero: both charges push a positive test charge towards $+x$.""",
        r"""$V=0$ đòi hỏi $\frac{6.0}{|x|}=\frac{2.0}{|x-0.40|}$. Giữa hai điện tích: $\frac{6.0}{x}=\frac{2.0}{0.40-x}$ cho $2.4=8.0x$, $x=0.30$ m. Bên phải $q_2$: $\frac{6.0}{x}=\frac{2.0}{x-0.40}$ cho $4.0x=2.4$, $x=0.60$ m. Bên trái $q_1$ điểm luôn gần điện tích lớn hơn, nên không có điểm nào. Tại $x=0.30$ m điện trường không bằng 0: cả hai điện tích đều đẩy (hoặc kéo) điện tích thử dương về phía $+x$.""",
        chk=["close(6.0/0.30 - 2.0/(0.40-0.30), 0)", "close(6.0/0.60 - 2.0/(0.60-0.40), 0)"])]),

S(115, ("Example 4.2: potential at the centre of a square", "Ví dụ 4.2: điện thế tại tâm hình vuông"),
  r"""Four charges at the corners of a square of side $d=1.3$ m: $+12$, $-24$, $+31$, $+17$ nC. Key idea: $V$ at P is the algebraic sum. All four charges are at the same distance $r=d/\sqrt2=0.919$ m from the centre, so only the total charge matters: $36$ nC. $V=\frac{(8.99\times10^9)(36\times10^{-9})}{0.919}=352\ \text{V}\approx350$ V. Figure (b): the dashed curve is the equipotential surface through P; it bends around the charges. Remark: the field at P is not obtained so simply; it needs vector addition with the individual charges.""",
  r"""Bốn điện tích ở bốn đỉnh hình vuông cạnh $d=1.3$ m: $+12$, $-24$, $+31$, $+17$ nC. Ý chính: $V$ tại P là tổng đại số. Cả bốn điện tích cách tâm cùng một khoảng $r=d/\sqrt2=0.919$ m, nên chỉ cần tổng điện tích: $36$ nC. $V=\frac{(8.99\times10^9)(36\times10^{-9})}{0.919}=352\ \text{V}\approx350$ V. Hình (b): đường nét đứt là mặt đẳng thế đi qua P; nó uốn quanh các điện tích. Nhận xét: điện trường tại P không tính đơn giản như vậy; nó cần cộng vectơ từng điện tích.""", 3,
  why=(r"""Exam-typical: potential at the centre of a square or triangle of charges, followed by the work to bring one more charge there, $W=qV$.""",
       r"""Dạng thi điển hình: điện thế tại tâm hình vuông hoặc tam giác điện tích, sau đó là công đưa thêm một điện tích đến đó, $W=qV$."""),
  ex=[E(r"""(cf. Halliday ch. 24, problems 17 and 44; Homework session 3, Q2 and Q6; new numbers.) Charges $+5.0$, $-3.0$, $+2.0$ and $+4.0$ nC sit at the corners of a square of side $0.50$ m. (a) Find $V$ at the centre. (b) How much work must an external agent do to bring a $+3.0$ nC charge from rest at infinity to rest at the centre?""",
        r"""(Tham khảo Halliday ch. 24, bài 17 và 44; Bài tập buổi 3, câu 2 và 6; số liệu mới.) Các điện tích $+5.0$, $-3.0$, $+2.0$ và $+4.0$ nC đặt ở bốn đỉnh hình vuông cạnh $0.50$ m. (a) Tính $V$ tại tâm. (b) Tác nhân bên ngoài phải sinh công bao nhiêu để đưa một điện tích $+3.0$ nC từ vô cùng (đứng yên) đến tâm (đứng yên)?""",
        r"""(a) $V=203$ V; (b) $W=6.10\times10^{-7}$ J""",
        r"""(a) $r=\frac{0.50}{\sqrt2}=0.354$ m for every charge; total charge $5.0-3.0+2.0+4.0=8.0$ nC. $V=\frac{(8.99\times10^9)(8.0\times10^{-9})}{0.354}=203$ V.

(b) $W_{\text{ext}}=\Delta U=q(V_{\text{centre}}-V_\infty)=(3.0\times10^{-9})(203)=6.10\times10^{-7}$ J.""",
        r"""(a) $r=\frac{0.50}{\sqrt2}=0.354$ m với mọi điện tích; tổng điện tích $5.0-3.0+2.0+4.0=8.0$ nC. $V=\frac{(8.99\times10^9)(8.0\times10^{-9})}{0.354}=203$ V.

(b) $W_{\text{ngoài}}=\Delta U=q(V_{\text{tâm}}-V_\infty)=(3.0\times10^{-9})(203)=6.10\times10^{-7}$ J.""",
        chk=["rel(8.99e9*(5.0-3.0+2.0+4.0)*1e-9/(0.50/sqrt(2)), 203, 1e-2)", "rel(3.0e-9*8.99e9*8.0e-9/(0.50/sqrt(2)), 6.10e-7, 1e-2)"])]),

S(116, ("Example 4.3: potential is a scalar, orientation is irrelevant", "Ví dụ 4.3: điện thế là vô hướng, sự sắp xếp không quan trọng"),
  r"""(a) Twelve electrons equally spaced on a circle of radius $R$: every one is at distance $R$ from the centre C, so $V=-12\frac{1}{4\pi\varepsilon_0}\frac{e}{R}$. The field vectors cancel in diametrically opposite pairs, so $\vec E=0$ at C. (b) The electrons are bunched on a $120^\circ$ arc. The potential is unchanged (the slide's "the potential is still in (a)" means "still the same as in (a)"), because each distance is still $R$ and a scalar does not care about directions. The field is no longer zero: it points towards the charges, because they are negative. Lesson: $\vec E=0$ does not imply $V=0$, and $V$ alone does not tell you $\vec E$ at one point.""",
  r"""(a) Mười hai electron cách đều nhau trên đường tròn bán kính $R$: mỗi electron đều cách tâm C một khoảng $R$, nên $V=-12\frac{1}{4\pi\varepsilon_0}\frac{e}{R}$. Các vectơ điện trường triệt tiêu từng cặp đối xứng qua tâm, nên $\vec E=0$ tại C. (b) Các electron dồn lại trên một cung $120^\circ$. Điện thế không đổi (câu "the potential is still in (a)" trên slide nghĩa là "vẫn như ở (a)"), vì mỗi khoảng cách vẫn là $R$ và đại lượng vô hướng không quan tâm đến hướng. Điện trường không còn bằng 0: nó hướng về phía các điện tích, vì chúng mang điện âm. Bài học: $\vec E=0$ không suy ra $V=0$, và chỉ biết $V$ tại một điểm thì không biết được $\vec E$ tại điểm đó.""", 3,
  why=(r"""Conceptual multiple-choice questions often test exactly this: same distances give the same potential, whatever the arrangement.""",
       r"""Câu trắc nghiệm khái niệm thường kiểm tra đúng điều này: cùng khoảng cách thì cùng điện thế, bất kể cách sắp xếp."""),
  ex=[E(r"""Nine equal charges $q=-1.5$ nC are fixed, equally spaced, on a circle of radius $6.0$ cm. (a) Find $V$ at the centre ($V=0$ at infinity). (b) The charges are then moved, along the circle, onto a half circle. What is $V$ at the centre now? Is $\vec E$ at the centre zero in (a)? in (b)?""",
        r"""Chín điện tích bằng nhau $q=-1.5$ nC được giữ cách đều nhau trên đường tròn bán kính $6.0$ cm. (a) Tính $V$ tại tâm ($V=0$ ở vô cùng). (b) Sau đó các điện tích được dời dọc đường tròn để dồn lên một nửa đường tròn. Lúc này $V$ tại tâm bằng bao nhiêu? $\vec E$ tại tâm có bằng 0 trong trường hợp (a) không? (b) thì sao?""",
        (r"""(a) and (b): $V=-2.02\times10^3$ V; $\vec E=0$ in (a), $\vec E\ne0$ in (b)""",
         r"""(a) và (b): $V=-2.02\times10^3$ V; $\vec E=0$ ở (a), $\vec E\ne0$ ở (b)"""),
        r"""(a) $V=9\,\frac{kq}{R}=9\,\frac{(8.99\times10^9)(-1.5\times10^{-9})}{0.060}=-2.02\times10^3$ V.

(b) Every charge is still $6.0$ cm from the centre, so $V=-2.02\times10^3$ V again. In (a) the symmetry makes $\vec E=0$ (nine equal vectors at $40^\circ$ steps add to zero). In (b) the field no longer cancels; it points towards the charges (they are negative).""",
        r"""(a) $V=9\,\frac{kq}{R}=9\,\frac{(8.99\times10^9)(-1.5\times10^{-9})}{0.060}=-2.02\times10^3$ V.

(b) Mỗi điện tích vẫn cách tâm $6.0$ cm, nên vẫn có $V=-2.02\times10^3$ V. Ở (a), nhờ đối xứng $\vec E=0$ (chín vectơ bằng nhau lệch nhau từng $40^\circ$ có tổng bằng 0). Ở (b) điện trường không còn triệt tiêu; nó hướng về phía các điện tích (vì chúng mang điện âm).""",
        chk="rel(9*8.99e9*(-1.5e-9)/0.060, -2.02e3, 1e-2)")]),

S(117, ("Potential of an electric dipole on its axis", "Điện thế của lưỡng cực điện trên trục"),
  r"""Charges $-q$ at $x=-d/2$ and $+q$ at $x=+d/2$, point P on the axis at $x>d/2$. Exactly,
$$V=\frac{q}{4\pi\varepsilon_0}\left[\frac1{x-\frac d2}-\frac1{x+\frac d2}\right]=\frac{1}{4\pi\varepsilon_0}\frac{qd}{x^2-d^2/4}.$$
The slide expands $\frac1{x\mp d/2}\simeq\frac1x\left(1\pm\frac d{2x}\right)$, which needs $x\gg d$ (it does not say so explicitly), and gets $V\simeq\frac{p}{4\pi\varepsilon_0x^2}$ with $p=qd$, $\vec p$ pointing from $-q$ to $+q$. The dipole potential falls as $1/r^2$, faster than a point charge's $1/r$, because the two charges nearly cancel. On the other side of the dipole ($x<-d/2$) $V$ is negative. General result (Halliday): $V=\frac{p\cos\theta}{4\pi\varepsilon_0r^2}$, which is zero on the perpendicular bisector plane.""",
  r"""Điện tích $-q$ tại $x=-d/2$ và $+q$ tại $x=+d/2$, điểm P trên trục tại $x>d/2$. Chính xác,
$$V=\frac{q}{4\pi\varepsilon_0}\left[\frac1{x-\frac d2}-\frac1{x+\frac d2}\right]=\frac{1}{4\pi\varepsilon_0}\frac{qd}{x^2-d^2/4}.$$
Slide khai triển $\frac1{x\mp d/2}\simeq\frac1x\left(1\pm\frac d{2x}\right)$, điều này cần $x\gg d$ (slide không nói rõ), và được $V\simeq\frac{p}{4\pi\varepsilon_0x^2}$ với $p=qd$, $\vec p$ hướng từ $-q$ sang $+q$. Điện thế của lưỡng cực giảm theo $1/r^2$, nhanh hơn $1/r$ của điện tích điểm, vì hai điện tích gần như triệt tiêu nhau. Ở phía bên kia lưỡng cực ($x<-d/2$) $V$ âm. Kết quả tổng quát (Halliday): $V=\frac{p\cos\theta}{4\pi\varepsilon_0r^2}$, bằng 0 trên mặt phẳng trung trực.""", 3,
  why=(r"""Molecules (water, ammonia) are dipoles; the $1/r^2$ fall-off and the approximation $x\gg d$ are typical exam points.""",
       r"""Các phân tử (nước, amoniac) là lưỡng cực; sự giảm theo $1/r^2$ và điều kiện gần đúng $x\gg d$ là các ý hay ra thi."""),
  ex=[E(r"""(cf. Halliday ch. 24, problem 21; Homework session 3, Q3; new numbers.) A water molecule has a dipole moment $p=6.2\times10^{-30}$ C m. Find the potential it produces at $40$ nm from it on the dipole axis, on the side of the positive end ($V=0$ at infinity).""",
        r"""(Tham khảo Halliday ch. 24, bài 21; Bài tập buổi 3, câu 3; số liệu mới.) Phân tử nước có mômen lưỡng cực $p=6.2\times10^{-30}$ C m. Tính điện thế nó tạo ra tại điểm cách nó $40$ nm trên trục lưỡng cực, về phía đầu dương ($V=0$ ở vô cùng).""",
        r"""$V=3.48\times10^{-5}$ V""",
        r"""$r=40$ nm is far larger than the molecule, so $V=\frac{kp}{r^2}=\frac{(8.99\times10^9)(6.2\times10^{-30})}{(40\times10^{-9})^2}=3.48\times10^{-5}$ V. On the negative side it would be $-3.48\times10^{-5}$ V, and zero on the perpendicular bisector plane.""",
        r"""$r=40$ nm lớn hơn rất nhiều so với kích thước phân tử, nên $V=\frac{kp}{r^2}=\frac{(8.99\times10^9)(6.2\times10^{-30})}{(40\times10^{-9})^2}=3.48\times10^{-5}$ V. Về phía đầu âm sẽ là $-3.48\times10^{-5}$ V, và bằng 0 trên mặt phẳng trung trực.""",
        chk=["rel(8.99e9*6.2e-30/(40e-9)**2, 3.48e-5, 1e-2)", "same(1/(x-d/2)-1/(x+d/2), d/(x**2-d**2/4))"])]),

S(118, ("Potential of a continuous charge distribution", "Điện thế của phân bố điện tích liên tục"),
  r"""Chop the body into small charges $dq$; each one acts like a point charge, $dV=\frac{1}{4\pi\varepsilon_0}\frac{dq}{r}$, and we add them: $V=\int\frac{1}{4\pi\varepsilon_0}\frac{dq}{r}$. Choose $dq$ by the geometry: $\lambda\,dx$ for a rod, $\sigma\,dA$ for a sheet, $\rho\,dV$ for a volume (careful: in $\rho\,dV$ the $dV$ is a volume element, not a potential; many books write $d\tau$). Recipe: (1) pick $dq$; (2) write its distance $r$ to P in terms of the integration variable; (3) integrate over the whole body. This is a scalar integral, much easier than the vector integral for $\vec E$ of Chapter 2.""",
  r"""Chia vật thành các điện tích nhỏ $dq$; mỗi phần tử xem như điện tích điểm, $dV=\frac{1}{4\pi\varepsilon_0}\frac{dq}{r}$, rồi cộng lại: $V=\int\frac{1}{4\pi\varepsilon_0}\frac{dq}{r}$. Chọn $dq$ theo hình học: $\lambda\,dx$ cho thanh, $\sigma\,dA$ cho mặt, $\rho\,dV$ cho khối (cẩn thận: trong $\rho\,dV$ thì $dV$ là phần tử thể tích, không phải điện thế; nhiều sách viết $d\tau$). Cách làm: (1) chọn $dq$; (2) viết khoảng cách $r$ từ nó đến P theo biến tích phân; (3) tích phân trên toàn vật. Đây là tích phân vô hướng, dễ hơn nhiều so với tích phân vectơ tính $\vec E$ ở Chương 2.""", 3,
  why=(r"""Rings, arcs, rods and disks are the continuous distributions asked in exams; for rings and arcs every $dq$ is at the same distance, so $V=kQ/R$ at once.""",
       r"""Vòng, cung, thanh và đĩa là các phân bố liên tục hay ra thi; với vòng và cung mọi $dq$ cách đều tâm, nên ngay lập tức $V=kQ/R$."""),
  ex=[E(r"""(cf. Halliday ch. 24, problem 24; Homework session 3, Q4; new numbers.) A plastic rod with charge $-18$ pC spread uniformly is bent into a quarter circle ($90^\circ$) of radius $3.0$ cm. Find $V$ at the centre of curvature ($V=0$ at infinity).""",
        r"""(Tham khảo Halliday ch. 24, bài 24; Bài tập buổi 3, câu 4; số liệu mới.) Một thanh nhựa mang điện tích $-18$ pC phân bố đều được uốn thành một phần tư đường tròn ($90^\circ$) bán kính $3.0$ cm. Tính $V$ tại tâm cong ($V=0$ ở vô cùng).""",
        r"""$V=-5.39$ V""",
        r"""Every element $dq$ is at the same distance $R$ from the centre, so $V=\int\frac{k\,dq}{R}=\frac{kQ}{R}=\frac{(8.99\times10^9)(-18\times10^{-12})}{0.030}=-5.39$ V. The angle of the arc does not matter for $V$ (it would for $\vec E$).""",
        r"""Mọi phần tử $dq$ đều cách tâm cùng khoảng $R$, nên $V=\int\frac{k\,dq}{R}=\frac{kQ}{R}=\frac{(8.99\times10^9)(-18\times10^{-12})}{0.030}=-5.39$ V. Góc của cung không ảnh hưởng đến $V$ (nhưng có ảnh hưởng đến $\vec E$).""",
        chk="rel(8.99e9*(-18e-12)/0.030, -5.39, 1e-2)")]),

S(119, ("Worked example: line of charge", "Ví dụ: thanh tích điện"),
  r"""A thin rod of length $L$ with uniform $\lambda>0$ lies on the $x$ axis from 0 to $L$; P is at height $d$ above the left end. Element: $dq=\lambda\,dx$ at distance $r=\sqrt{x^2+d^2}$. Then $V=\frac{\lambda}{4\pi\varepsilon_0}\int_0^L\frac{dx}{\sqrt{x^2+d^2}}$, and the standard integral $\int\frac{dx}{\sqrt{x^2+d^2}}=\ln\left(x+\sqrt{x^2+d^2}\right)$ gives
$$V=\frac{\lambda}{4\pi\varepsilon_0}\ln\left[\frac{L+\sqrt{L^2+d^2}}{d}\right].$$
Sanity check: far away ($d\gg L$) the logarithm is about $L/d$, so $V\approx\frac{\lambda L}{4\pi\varepsilon_0d}=\frac{kQ}{d}$, the point-charge result.""",
  r"""Một thanh mảnh dài $L$, mật độ điện tích dài đều $\lambda>0$, nằm trên trục $x$ từ 0 đến $L$; P ở độ cao $d$ phía trên đầu trái. Phần tử: $dq=\lambda\,dx$ cách P một khoảng $r=\sqrt{x^2+d^2}$. Khi đó $V=\frac{\lambda}{4\pi\varepsilon_0}\int_0^L\frac{dx}{\sqrt{x^2+d^2}}$, và tích phân chuẩn $\int\frac{dx}{\sqrt{x^2+d^2}}=\ln\left(x+\sqrt{x^2+d^2}\right)$ cho
$$V=\frac{\lambda}{4\pi\varepsilon_0}\ln\left[\frac{L+\sqrt{L^2+d^2}}{d}\right].$$
Kiểm tra: ở xa ($d\gg L$) logarit xấp xỉ $L/d$, nên $V\approx\frac{\lambda L}{4\pi\varepsilon_0d}=\frac{kQ}{d}$, đúng kết quả của điện tích điểm.""", 2,
  ex=[E(r"""For the rod of slide 119 take $\lambda=3.0$ nC/m, $L=20$ cm and $d=15$ cm. Find $V$ at P.""",
        r"""Với thanh ở slide 119 cho $\lambda=3.0$ nC/m, $L=20$ cm và $d=15$ cm. Tính $V$ tại P.""",
        r"""$V=29.6$ V""",
        r"""$\sqrt{L^2+d^2}=\sqrt{0.20^2+0.15^2}=0.25$ m. $V=k\lambda\ln\frac{0.20+0.25}{0.15}=(8.99\times10^9)(3.0\times10^{-9})\ln3=(26.97)(1.099)=29.6$ V.""",
        r"""$\sqrt{L^2+d^2}=\sqrt{0.20^2+0.15^2}=0.25$ m. $V=k\lambda\ln\frac{0.20+0.25}{0.15}=(8.99\times10^9)(3.0\times10^{-9})\ln3=(26.97)(1.099)=29.6$ V.""",
        chk=["rel(8.99e9*3.0e-9*log((0.20+sqrt(0.20**2+0.15**2))/0.15), 29.6, 1e-2)", "same(diff(log(x+sqrt(x**2+d**2)), x), 1/sqrt(x**2+d**2))"])]),

S(120, ("Worked example: charged disk", "Ví dụ: đĩa tích điện"),
  r"""Note: the slide's sentence says "Electric field at points on the central axis", but what is computed is the **electric potential** on the axis. Split the disk into rings of radius $R'$ and width $dR'$: $dq=\sigma(2\pi R')\,dR'$, and every point of a ring is at the same distance $\sqrt{z^2+R'^2}$ from P. Then
$$V=\frac{\sigma}{4\varepsilon_0}\int_0^R\frac{2R'\,dR'}{\sqrt{z^2+R'^2}}=\frac{\sigma}{2\varepsilon_0}\left(\sqrt{z^2+R^2}-z\right).$$
Beware of the notation in the inset at the top right: there $r$ is the ring radius, while in the formulas $R'$ is the ring radius and $r$ the distance to P. Checks: at the centre $V=\sigma R/(2\varepsilon_0)$; far away $V\to kQ/z$ with $Q=\sigma\pi R^2$.""",
  r"""Lưu ý: câu trên slide ghi "Electric field at points on the central axis" (điện trường trên trục), nhưng đại lượng được tính là **điện thế** trên trục. Chia đĩa thành các vành bán kính $R'$, bề rộng $dR'$: $dq=\sigma(2\pi R')\,dR'$, và mọi điểm của một vành cách P cùng một khoảng $\sqrt{z^2+R'^2}$. Khi đó
$$V=\frac{\sigma}{4\varepsilon_0}\int_0^R\frac{2R'\,dR'}{\sqrt{z^2+R'^2}}=\frac{\sigma}{2\varepsilon_0}\left(\sqrt{z^2+R^2}-z\right).$$
Cẩn thận với ký hiệu ở hình nhỏ góc trên bên phải: ở đó $r$ là bán kính vành, còn trong công thức $R'$ là bán kính vành và $r$ là khoảng cách đến P. Kiểm tra: tại tâm $V=\sigma R/(2\varepsilon_0)$; ở xa $V\to kQ/z$ với $Q=\sigma\pi R^2$.""", 2,
  ex=[E(r"""A plastic disk of radius $R=5.0$ cm carries $\sigma=2.0\ \mu\text{C/m}^2$ on one face. Find $V$ on its axis (a) at the centre, $z=0$; (b) at $z=12$ cm. Compare (b) with $kQ/z$.""",
        r"""Một đĩa nhựa bán kính $R=5.0$ cm mang mật độ điện mặt $\sigma=2.0\ \mu\text{C/m}^2$ trên một mặt. Tính $V$ trên trục của đĩa (a) tại tâm, $z=0$; (b) tại $z=12$ cm. So sánh (b) với $kQ/z$.""",
        (r"""(a) $5.65\times10^3$ V; (b) $1.13\times10^3$ V (point-charge estimate $1.18\times10^3$ V)""",
         r"""(a) $5.65\times10^3$ V; (b) $1.13\times10^3$ V (ước lượng điện tích điểm $1.18\times10^3$ V)"""),
        r"""$\frac{\sigma}{2\varepsilon_0}=\frac{2.0\times10^{-6}}{2(8.85\times10^{-12})}=1.13\times10^5$ V/m.

(a) $V=\frac{\sigma}{2\varepsilon_0}R=(1.13\times10^5)(0.050)=5.65\times10^3$ V.

(b) $\sqrt{0.12^2+0.05^2}=0.13$ m, so $V=(1.13\times10^5)(0.13-0.12)=1.13\times10^3$ V. With $Q=\sigma\pi R^2=1.57\times10^{-8}$ C, $kQ/z=1.18\times10^3$ V, only about 4% above the exact value already at $z=2.4R$.""",
        r"""$\frac{\sigma}{2\varepsilon_0}=\frac{2.0\times10^{-6}}{2(8.85\times10^{-12})}=1.13\times10^5$ V/m.

(a) $V=\frac{\sigma}{2\varepsilon_0}R=(1.13\times10^5)(0.050)=5.65\times10^3$ V.

(b) $\sqrt{0.12^2+0.05^2}=0.13$ m, nên $V=(1.13\times10^5)(0.13-0.12)=1.13\times10^3$ V. Với $Q=\sigma\pi R^2=1.57\times10^{-8}$ C, $kQ/z=1.18\times10^3$ V, chỉ lớn hơn giá trị chính xác khoảng 4% ngay khi $z=2.4R$.""",
        chk=["rel(2.0e-6/(2*8.85e-12)*0.050, 5.65e3, 1e-2)", "rel(2.0e-6/(2*8.85e-12)*(sqrt(0.12**2+0.05**2)-0.12), 1.13e3, 1e-2)",
             "rel(8.99e9*2.0e-6*pi*0.050**2/0.12, 1.18e3, 1e-2)"])]),

S(121, ("Calculating the field from the potential", "Tính điện trường từ điện thế"),
  r"""The reverse direction (the slide's heading "Calculating the of Field" should read "Calculating the Field"). Move $q_0$ by $d\vec s$ from one equipotential to the next: the field does $q_0\vec E\cdot d\vec s=-q_0\,dV$, so $E\cos\theta=-\frac{dV}{ds}$, i.e. the component of $\vec E$ along any direction $s$ is $E_s=-\frac{\partial V}{\partial s}$. Along the axes: $E_x=-\frac{\partial V}{\partial x}$, $E_y=-\frac{\partial V}{\partial y}$, $E_z=-\frac{\partial V}{\partial z}$, in short $\vec E=-\nabla V$. For a uniform field $E=-\Delta V/\Delta s$. $\vec E$ points from high to low $V$, perpendicular to the equipotentials, and is strongest where the equipotentials are closest together. Classic slip: forgetting the minus sign.""",
  r"""Chiều ngược lại (tiêu đề "Calculating the of Field" trên slide nên đọc là "Calculating the Field"). Dời $q_0$ một đoạn $d\vec s$ từ mặt đẳng thế này sang mặt kế tiếp: điện trường sinh công $q_0\vec E\cdot d\vec s=-q_0\,dV$, nên $E\cos\theta=-\frac{dV}{ds}$, tức là thành phần của $\vec E$ theo một phương $s$ bất kỳ là $E_s=-\frac{\partial V}{\partial s}$. Theo các trục: $E_x=-\frac{\partial V}{\partial x}$, $E_y=-\frac{\partial V}{\partial y}$, $E_z=-\frac{\partial V}{\partial z}$, viết gọn $\vec E=-\nabla V$. Với điện trường đều $E=-\Delta V/\Delta s$. $\vec E$ hướng từ $V$ cao đến $V$ thấp, vuông góc với các mặt đẳng thế, và mạnh nhất ở nơi các mặt đẳng thế sít nhau nhất. Lỗi kinh điển: quên dấu trừ.""", 3,
  why=(r"""Exam pattern: "given $V(x,y)$, find $\vec E$ at a point": take partial derivatives, change sign, substitute.""",
       r"""Dạng đề: "cho $V(x,y)$, tìm $\vec E$ tại một điểm": lấy đạo hàm riêng, đổi dấu, thay số."""),
  ex=[E(r"""(cf. Halliday ch. 24, problem 35; Homework session 3, Q5; new numbers.) In the $xy$ plane $V=(4.0\ \mathrm{V/m^2})x^2-(2.0\ \mathrm{V/m^2})y^2$. Find $\vec E$ at the point $(1.0\ \text{m},3.0\ \text{m})$ and its magnitude.""",
        r"""(Tham khảo Halliday ch. 24, bài 35; Bài tập buổi 3, câu 5; số liệu mới.) Trong mặt phẳng $xy$, $V=(4.0\ \mathrm{V/m^2})x^2-(2.0\ \mathrm{V/m^2})y^2$. Tìm $\vec E$ tại điểm $(1.0\ \text{m},3.0\ \text{m})$ và độ lớn của nó.""",
        r"""$\vec E=(-8.0\,\hat i+12\,\hat j)$ V/m, $E=14.4$ V/m""",
        r"""$E_x=-\frac{\partial V}{\partial x}=-8.0x=-8.0$ V/m and $E_y=-\frac{\partial V}{\partial y}=+4.0y=+12$ V/m at the point. $E=\sqrt{8.0^2+12^2}=14.4$ V/m.""",
        r"""$E_x=-\frac{\partial V}{\partial x}=-8.0x=-8.0$ V/m và $E_y=-\frac{\partial V}{\partial y}=+4.0y=+12$ V/m tại điểm đó. $E=\sqrt{8.0^2+12^2}=14.4$ V/m.""",
        chk=["same(-diff(4*x**2-2*y**2, x).subs({x: 1, y: 3}), -8)", "same(-diff(4*x**2-2*y**2, y).subs({x: 1, y: 3}), 12)", "rel(sqrt(8**2+12**2), 14.4, 1e-2)"])]),

S(122, ("Example 4.4: the field of a disk from its potential", "Ví dụ 4.4: điện trường của đĩa suy từ điện thế"),
  r"""Start from the disk potential of slide 120 and differentiate: $\frac{d}{dz}\left(\sqrt{z^2+R^2}-z\right)=\frac{z}{\sqrt{z^2+R^2}}-1$, so
$$E_z=-\frac{\partial V}{\partial z}=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)\quad(z>0).$$
By symmetry $E_x=E_y=0$ on the axis, so this is the whole field. It is the same result as the direct integration of Chapter 2, with much less work: one scalar integral and one derivative. Limit $R\to\infty$: $E=\sigma/(2\varepsilon_0)$, the field of an infinite charged sheet found with Gauss's law. (The picture on the slide shows one ring of the disk, at distance $\sqrt{z^2+R^2}$ from P.)""",
  r"""Xuất phát từ điện thế của đĩa ở slide 120 và lấy đạo hàm: $\frac{d}{dz}\left(\sqrt{z^2+R^2}-z\right)=\frac{z}{\sqrt{z^2+R^2}}-1$, nên
$$E_z=-\frac{\partial V}{\partial z}=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)\quad(z>0).$$
Do đối xứng $E_x=E_y=0$ trên trục, nên đây là toàn bộ điện trường. Đó cũng là kết quả tích phân trực tiếp ở Chương 2, nhưng ít công sức hơn nhiều: một tích phân vô hướng và một phép đạo hàm. Giới hạn $R\to\infty$: $E=\sigma/(2\varepsilon_0)$, điện trường của mặt phẳng tích điện vô hạn tìm được bằng định luật Gauss. (Hình trên slide vẽ một vành của đĩa, cách P một khoảng $\sqrt{z^2+R^2}$.)""", 3,
  why=(r"""The strategy "find $V$ (scalar), then differentiate" is often the fastest way to the field of a symmetric distribution.""",
       r"""Chiến lược "tìm $V$ (vô hướng) rồi lấy đạo hàm" thường là đường nhanh nhất để có điện trường của một phân bố đối xứng."""),
  ex=[E(r"""For the disk of the slide 120 exercise ($R=5.0$ cm, $\sigma=2.0\ \mu\text{C/m}^2$), find $E_z$ on the axis at $z=12$ cm, using $E_z=-dV/dz$.""",
        r"""Với đĩa trong bài tập của slide 120 ($R=5.0$ cm, $\sigma=2.0\ \mu\text{C/m}^2$), tìm $E_z$ trên trục tại $z=12$ cm, dùng $E_z=-dV/dz$.""",
        r"""$E_z=8.69\times10^3$ V/m""",
        r"""$E_z=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)=(1.13\times10^5)\left(1-\frac{0.12}{0.13}\right)=(1.13\times10^5)(0.0769)=8.69\times10^3$ V/m, pointing away from the disk (along $+z$) because $\sigma>0$.""",
        r"""$E_z=\frac{\sigma}{2\varepsilon_0}\left(1-\frac{z}{\sqrt{z^2+R^2}}\right)=(1.13\times10^5)\left(1-\frac{0.12}{0.13}\right)=(1.13\times10^5)(0.0769)=8.69\times10^3$ V/m, hướng ra xa đĩa (theo $+z$) vì $\sigma>0$.""",
        chk=["same(-diff(sqrt(z**2+a**2)-z, z), 1 - z/sqrt(z**2+a**2))", "rel(2.0e-6/(2*8.85e-12)*(1-0.12/sqrt(0.12**2+0.05**2)), 8.69e3, 1e-2)"])]),

S(123, ("Potential energy of a two-particle system, via the potential", "Thế năng của hệ hai hạt, qua điện thế"),
  r"""A second derivation of $U=kq_1q_2/r$, now with the potential. Bring particle 1 from infinity to distance $r$ from particle 2: $U_f-U_i=q_1(V_f-V_i)$. Initially $U_i=0$ and the potential of particle 2 at infinity is $V_i=0$; at distance $r$ it is $V_f=\frac{1}{4\pi\varepsilon_0}\frac{q_2}{r}$ (green arrow). Hence $U=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r}$. The starred rule: **the total potential energy of a system is the sum of the energies of every pair**. Physically, $U$ is the work an external agent must do to assemble the system from charges at rest at infinity.""",
  r"""Cách dẫn thứ hai của $U=kq_1q_2/r$, lần này qua điện thế. Đưa hạt 1 từ vô cùng đến khoảng cách $r$ tính từ hạt 2: $U_f-U_i=q_1(V_f-V_i)$. Ban đầu $U_i=0$ và điện thế của hạt 2 ở vô cùng là $V_i=0$; ở khoảng cách $r$ thì $V_f=\frac{1}{4\pi\varepsilon_0}\frac{q_2}{r}$ (mũi tên xanh lá). Suy ra $U=\frac{1}{4\pi\varepsilon_0}\frac{q_1q_2}{r}$. Quy tắc có dấu sao: **thế năng toàn phần của một hệ bằng tổng thế năng của mọi cặp**. Về mặt vật lý, $U$ là công mà tác nhân bên ngoài phải thực hiện để lắp ráp hệ từ các điện tích đứng yên ở vô cùng.""", 2),

S(124, ("Example 4.5: energy of three charges on a triangle", "Ví dụ 4.5: năng lượng của ba điện tích trên tam giác"),
  r"""Note: the heading "Exp 4.5: Finding the field from the potential" is copied from Example 4.4; this example is about the **potential energy of a system of charges**. Equilateral triangle of side $d=12$ cm, $q_1=+q$, $q_2=-4q$, $q_3=+2q$, $q=150$ nC. Three pairs, all at distance $d$: $(+q)(-4q)+(+q)(+2q)+(-4q)(+2q)=-10q^2$. So $U=-\frac{10\,kq^2}{d}=-\frac{(8.99\times10^9)(10)(150\times10^{-9})^2}{0.12}=-1.69\times10^{-2}\ \text{J}\approx-17$ mJ. Meaning: assembling the triangle from charges at rest at infinity takes $-17$ mJ of external work (the attractions win); to pull the charges apart completely, an external agent must supply $+17$ mJ.""",
  r"""Lưu ý: tiêu đề "Exp 4.5: Finding the field from the potential" bị chép từ Ví dụ 4.4; ví dụ này nói về **thế năng của một hệ điện tích**. Tam giác đều cạnh $d=12$ cm, $q_1=+q$, $q_2=-4q$, $q_3=+2q$, $q=150$ nC. Ba cặp, đều cách nhau $d$: $(+q)(-4q)+(+q)(+2q)+(-4q)(+2q)=-10q^2$. Vậy $U=-\frac{10\,kq^2}{d}=-\frac{(8.99\times10^9)(10)(150\times10^{-9})^2}{0.12}=-1.69\times10^{-2}\ \text{J}\approx-17$ mJ. Ý nghĩa: lắp ráp tam giác từ các điện tích đứng yên ở vô cùng cần công bên ngoài $-17$ mJ (lực hút chiếm ưu thế); để tách hẳn các điện tích ra xa, tác nhân bên ngoài phải cung cấp $+17$ mJ.""", 3,
  why=(r"""A standard exam question; the sign of $U$ and its meaning (work to assemble or to separate) are always asked.""",
       r"""Câu hỏi chuẩn của đề thi; dấu của $U$ và ý nghĩa của nó (công lắp ráp hay công tách rời) luôn được hỏi."""),
  ex=[E(r"""Three charges $q_1=+q$, $q_2=-2q$, $q_3=+3q$ with $q=100$ nC sit at the corners of an equilateral triangle of side $10$ cm. Find the potential energy of the system. How much work must an external agent do to separate them to infinity?""",
        r"""Ba điện tích $q_1=+q$, $q_2=-2q$, $q_3=+3q$ với $q=100$ nC đặt ở ba đỉnh tam giác đều cạnh $10$ cm. Tính thế năng của hệ. Tác nhân bên ngoài phải sinh công bao nhiêu để tách chúng ra xa vô cùng?""",
        (r"""$U=-4.50$ mJ; separating them takes $+4.50$ mJ""", r"""$U=-4.50$ mJ; tách chúng ra cần $+4.50$ mJ"""),
        r"""Sum of pair products: $(1)(-2)+(1)(3)+(-2)(3)=-5$, in units of $q^2$. $U=-\frac{5kq^2}{d}=-\frac{5(8.99\times10^9)(100\times10^{-9})^2}{0.10}=-4.50\times10^{-3}$ J. Separating them (rest to rest) needs $W_{\text{ext}}=0-U=+4.50$ mJ.""",
        r"""Tổng các tích theo cặp: $(1)(-2)+(1)(3)+(-2)(3)=-5$, theo đơn vị $q^2$. $U=-\frac{5kq^2}{d}=-\frac{5(8.99\times10^9)(100\times10^{-9})^2}{0.10}=-4.50\times10^{-3}$ J. Tách chúng ra (từ đứng yên đến đứng yên) cần $W_{\text{ngoài}}=0-U=+4.50$ mJ.""",
        chk="rel(8.99e9*(100e-9)**2*((1)*(-2)+(1)*(3)+(-2)*(3))/0.10, -4.50e-3, 1e-2)")]),

S(125, ("Example 4.6: alpha particle and gold nucleus", "Ví dụ 4.6: hạt alpha và hạt nhân vàng"),
  r"""Energy conservation with electric potential energy. The alpha particle ($2e$) comes from far away, heads straight at the gold nucleus ($79e$, assumed fixed because it is much heavier), stops momentarily at $r=9.23$ fm and turns back. $K_i+U_i=K_f+U_f$ with $U_i=0$ (far away) and $K_f=0$ (turning point):
$$K_i=\frac{1}{4\pi\varepsilon_0}\frac{(2e)(79e)}{r}=\frac{(8.99\times10^9)(158)(1.60\times10^{-19})^2}{9.23\times10^{-15}}=3.94\times10^{-12}\ \text{J}=24.6\ \text{MeV}.$$
Convert with $1\ \text{MeV}=1.60\times10^{-13}$ J. The same equation, read backwards, gives the distance of closest approach for a given kinetic energy.""",
  r"""Bảo toàn năng lượng với thế năng điện. Hạt alpha ($2e$) từ rất xa lao thẳng vào hạt nhân vàng ($79e$, xem như đứng yên vì nặng hơn nhiều), dừng lại tức thời tại $r=9.23$ fm rồi quay ngược lại. $K_i+U_i=K_f+U_f$ với $U_i=0$ (ở xa) và $K_f=0$ (điểm quay lui):
$$K_i=\frac{1}{4\pi\varepsilon_0}\frac{(2e)(79e)}{r}=\frac{(8.99\times10^9)(158)(1.60\times10^{-19})^2}{9.23\times10^{-15}}=3.94\times10^{-12}\ \text{J}=24.6\ \text{MeV}.$$
Đổi đơn vị với $1\ \text{MeV}=1.60\times10^{-13}$ J. Cùng phương trình đó, đọc theo chiều ngược lại, cho khoảng cách gần nhất ứng với một động năng cho trước.""", 3,
  why=(r"""Closest-approach and accelerated-particle questions are solved with exactly this two-line energy balance.""",
       r"""Các bài khoảng cách gần nhất và hạt được gia tốc được giải đúng bằng cân bằng năng lượng hai dòng này."""),
  ex=[E(r"""A proton with kinetic energy $5.0$ MeV, far away, moves head-on towards a gold nucleus (charge $79e$, assumed fixed). Find the distance of closest approach.""",
        r"""Một proton có động năng $5.0$ MeV khi ở xa, chuyển động thẳng vào một hạt nhân vàng (điện tích $79e$, xem như đứng yên). Tìm khoảng cách gần nhất.""",
        r"""$r_{\min}=2.27\times10^{-14}\ \text{m}=22.7\ \text{fm}$""",
        r"""At closest approach $K=0$: $K_i=\frac{k(e)(79e)}{r_{\min}}$, so $r_{\min}=\frac{k\,79e^2}{K_i}=\frac{(8.99\times10^9)(79)(1.60\times10^{-19})^2}{(5.0\times10^6)(1.60\times10^{-19})}=2.27\times10^{-14}$ m $=22.7$ fm.""",
        r"""Tại điểm gần nhất $K=0$: $K_i=\frac{k(e)(79e)}{r_{\min}}$, nên $r_{\min}=\frac{k\,79e^2}{K_i}=\frac{(8.99\times10^9)(79)(1.60\times10^{-19})^2}{(5.0\times10^6)(1.60\times10^{-19})}=2.27\times10^{-14}$ m $=22.7$ fm.""",
        chk="rel(8.99e9*79*(1.60e-19)**2/(5.0e6*1.60e-19), 2.27e-14, 1e-2)"),
      E(r"""An electron starts from rest and is accelerated through a potential difference of $150$ V (it moves to the higher potential). Find its final speed ($m_e=9.11\times10^{-31}$ kg).""",
        r"""Một electron xuất phát từ trạng thái nghỉ và được gia tốc qua hiệu điện thế $150$ V (nó đi về phía điện thế cao hơn). Tính tốc độ cuối của nó ($m_e=9.11\times10^{-31}$ kg).""",
        r"""$v=7.26\times10^6$ m/s""",
        r"""$\Delta U=q\Delta V=(-1.60\times10^{-19})(+150)=-2.40\times10^{-17}$ J, so $K=-\Delta U=2.40\times10^{-17}$ J $=150$ eV. $v=\sqrt{2K/m_e}=\sqrt{2(2.40\times10^{-17})/9.11\times10^{-31}}=7.26\times10^6$ m/s (about 2.4% of the speed of light, so non-relativistic is fine).""",
        r"""$\Delta U=q\Delta V=(-1.60\times10^{-19})(+150)=-2.40\times10^{-17}$ J, nên $K=-\Delta U=2.40\times10^{-17}$ J $=150$ eV. $v=\sqrt{2K/m_e}=\sqrt{2(2.40\times10^{-17})/9.11\times10^{-31}}=7.26\times10^6$ m/s (khoảng 2.4% tốc độ ánh sáng, nên dùng cơ học phi tương đối tính là được).""",
        chk="rel(sqrt(2*1.60e-19*150/9.11e-31), 7.26e6, 1e-2)")]),

S(126, ("Potential of a charged isolated conductor", "Điện thế của vật dẫn tích điện cô lập"),
  r"""Last slide of Part A. In electrostatic equilibrium the excess charge of a conductor sits entirely on its outer surface, arranged so that: (1) the whole conductor, interior included, is at one potential (inside $\vec E=0$, so $\Delta V=-\int\vec E\cdot d\vec s=0$ between any two points); (2) at every interior point the field of the surface charges cancels any external field (this is how a conductor shields its inside); (3) just outside, the field is perpendicular to the surface (a tangential component would push the charges along the surface). So the surface of a conductor is an equipotential. For a sphere of radius $R$ with charge $Q$: $V=kQ/R$ on the surface and everywhere inside, $V=kQ/r$ outside. Note: inside, $\vec E=0$ but $V\ne0$.""",
  r"""Slide cuối của Phần A. Ở trạng thái cân bằng tĩnh điện, điện tích dư của vật dẫn nằm hoàn toàn trên mặt ngoài, phân bố sao cho: (1) toàn bộ vật dẫn, kể cả bên trong, có cùng một điện thế (bên trong $\vec E=0$, nên $\Delta V=-\int\vec E\cdot d\vec s=0$ giữa hai điểm bất kỳ); (2) tại mọi điểm bên trong, điện trường của điện tích mặt triệt tiêu mọi điện trường ngoài (đây là cách vật dẫn che chắn phần bên trong); (3) ngay bên ngoài, điện trường vuông góc với bề mặt (nếu có thành phần tiếp tuyến, điện tích sẽ bị đẩy dọc bề mặt). Vậy bề mặt vật dẫn là một mặt đẳng thế. Với quả cầu bán kính $R$ mang điện tích $Q$: $V=kQ/R$ trên mặt và ở mọi điểm bên trong, $V=kQ/r$ bên ngoài. Lưu ý: bên trong $\vec E=0$ nhưng $V\ne0$.""", 3,
  why=(r"""Spheres and concentric shells are a favourite midterm question ($E$ and $V$ at several radii); the key facts are $\vec E=0$ inside, $V$ constant inside, and $V=kQ/r$ outside.""",
       r"""Quả cầu và các vỏ cầu đồng tâm là câu hỏi ưa thích của đề giữa kỳ ($E$ và $V$ tại nhiều bán kính); các ý chính là $\vec E=0$ bên trong, $V$ không đổi bên trong, và $V=kQ/r$ bên ngoài."""),
  ex=[E(r"""(cf. Halliday ch. 24, problem 66; Homework session 3, Q8; new numbers.) Two concentric thin conducting shells: $R_1=0.20$ m with $q_1=+3.0\ \mu\text{C}$, and $R_2=0.50$ m with $q_2=-1.0\ \mu\text{C}$. With $V=0$ at infinity, find $V$ at (a) $r=0.30$ m, (b) the centre, (c) $r=1.0$ m.""",
        r"""(Tham khảo Halliday ch. 24, bài 66; Bài tập buổi 3, câu 8; số liệu mới.) Hai vỏ cầu dẫn điện mỏng đồng tâm: $R_1=0.20$ m mang $q_1=+3.0\ \mu\text{C}$, và $R_2=0.50$ m mang $q_2=-1.0\ \mu\text{C}$. Với $V=0$ ở vô cùng, tính $V$ tại (a) $r=0.30$ m, (b) tâm, (c) $r=1.0$ m.""",
        r"""(a) $7.19\times10^4$ V; (b) $1.17\times10^5$ V; (c) $1.80\times10^4$ V""",
        r"""Each shell contributes $kq/r$ outside itself and the constant $kq/R$ inside itself.

(a) Outside shell 1, inside shell 2: $V=\frac{kq_1}{r}+\frac{kq_2}{R_2}=(8.99\times10^9)\left(\frac{3.0\times10^{-6}}{0.30}-\frac{1.0\times10^{-6}}{0.50}\right)=7.19\times10^4$ V.

(b) Inside both: $V=\frac{kq_1}{R_1}+\frac{kq_2}{R_2}=(8.99\times10^9)(1.5\times10^{-5}-2.0\times10^{-6})=1.17\times10^5$ V.

(c) Outside both: $V=\frac{k(q_1+q_2)}{r}=\frac{(8.99\times10^9)(2.0\times10^{-6})}{1.0}=1.80\times10^4$ V.""",
        r"""Mỗi vỏ cầu đóng góp $kq/r$ ở bên ngoài nó và hằng số $kq/R$ ở bên trong nó.

(a) Ngoài vỏ 1, trong vỏ 2: $V=\frac{kq_1}{r}+\frac{kq_2}{R_2}=(8.99\times10^9)\left(\frac{3.0\times10^{-6}}{0.30}-\frac{1.0\times10^{-6}}{0.50}\right)=7.19\times10^4$ V.

(b) Bên trong cả hai: $V=\frac{kq_1}{R_1}+\frac{kq_2}{R_2}=(8.99\times10^9)(1.5\times10^{-5}-2.0\times10^{-6})=1.17\times10^5$ V.

(c) Bên ngoài cả hai: $V=\frac{k(q_1+q_2)}{r}=\frac{(8.99\times10^9)(2.0\times10^{-6})}{1.0}=1.80\times10^4$ V.""",
        chk=["rel(8.99e9*(3.0e-6/0.30-1.0e-6/0.50), 7.19e4, 1e-2)", "rel(8.99e9*(3.0e-6/0.20-1.0e-6/0.50), 1.17e5, 1e-2)", "rel(8.99e9*(3.0e-6-1.0e-6)/1.0, 1.80e4, 1e-2)"])]),
]
