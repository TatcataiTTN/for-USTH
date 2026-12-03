# -*- coding: utf-8 -*-
"""Physics II, Lecture L07 (Part B slides 41-52 of 52): electromagnetic induction - experiments, magnetic flux, Faraday's law,
Lenz's law, induced electric field, inductance of a solenoid, self-induction, mutual induction; appendix: field of a long wire."""
from lec_lib import S, E

LECTURE = dict(id="L07", pages=12,
    title=("Induction and inductance", "Cảm ứng điện từ và độ tự cảm"),
    chapter="Chapter 7 · Induction and inductance (Part B slides 41–52 of 52) · Chương 7 · Cảm ứng điện từ và độ tự cảm (slide 41–52 trên 52)",
    books="Halliday ch. 30 · Young and Freedman ch. 29–30",
    intro=(r"""This lecture is the last chapter of the magnetism part: **electromagnetic induction**. Slides 41–43 show the experiments (a magnet moved in and out of a coil, a loop of wire held over an induction cooker). Slide 44 defines the **magnetic flux**, slide 45 gives **Faraday's law** and the three ways to change a flux, and slide 46 gives **Lenz's law** for the direction of the induced current. Slides 47–48 explain induction as an **induced electric field** whose lines are closed loops. Slides 49–51 introduce the **inductance** of a solenoid, **self-induction** and **mutual induction**. Slide 52 is an appendix: the field of a long straight wire from the Biot–Savart law.

Plan: spend most of the time on slides 44–46 (flux, Faraday, Lenz), because every final exam has an emf calculation and a direction question. The four standard emf situations (a changing field, a rod sliding on rails, a rotating coil, a coil inside a solenoid) are given as exercises on slide 45. Then inductance: $L=\mu_0N^2A/l$ and $\xi_L=-L\,di/dt$; the energy $\frac12Li^2$ is added from the textbook because it is often asked. The deck has only 12 slides, so the exercises carry much of the practice.""",
           r"""Bài này là chương cuối của phần từ học: **cảm ứng điện từ**. Slide 41–43 trình bày các thí nghiệm (nam châm đưa vào và rút ra khỏi cuộn dây, một vòng dây đặt trên bếp từ). Slide 44 định nghĩa **từ thông**, slide 45 phát biểu **định luật Faraday** và ba cách làm thay đổi từ thông, slide 46 phát biểu **định luật Lenz** cho chiều của dòng điện cảm ứng. Slide 47–48 giải thích cảm ứng bằng **điện trường cảm ứng** có đường sức khép kín. Slide 49–51 giới thiệu **độ tự cảm** của ống dây, hiện tượng **tự cảm** và **hỗ cảm**. Slide 52 là phụ lục: từ trường của dây dẫn thẳng dài tính bằng định luật Biot–Savart.

Kế hoạch: dành phần lớn thời gian cho slide 44–46 (từ thông, Faraday, Lenz), vì đề thi cuối kỳ nào cũng có một câu tính suất điện động và một câu xác định chiều. Bốn tình huống suất điện động chuẩn (từ trường biến thiên, thanh trượt trên ray, khung dây quay, cuộn dây đặt trong ống dây) được cho thành bài tập ở slide 45. Sau đó là độ tự cảm: $L=\mu_0N^2A/l$ và $\xi_L=-L\,di/dt$; năng lượng $\frac12Li^2$ được bổ sung từ giáo trình vì hay được hỏi. Bộ slide chỉ có 12 trang nên phần bài tập gánh phần lớn việc luyện tập."""))

SLIDES = [
S(41, ("Induction: the basic experiment", "Cảm ứng: thí nghiệm cơ bản"),
  r"""So far a current produced a magnetic field (Biot–Savart, Ampère). Today we ask the reverse question: can a magnetic field produce a current? The picture shows the classic experiment of Faraday (1831): a coil connected to a galvanometer and a bar magnet pushed into it. The needle moves **only while the magnet moves**; a magnet resting inside the coil gives nothing. This is **electromagnetic induction**, and the words "under some conditions" on the slide are the whole chapter: the condition is that the magnetic flux through the circuit must **change**. The menu on the left is our plan: flux, Faraday's law, Lenz's law, induced electric fields, inductance, self- and mutual induction.""",
  r"""Đến nay ta đã thấy dòng điện sinh ra từ trường (Biot–Savart, Ampère). Hôm nay ta hỏi điều ngược lại: từ trường có sinh ra dòng điện được không? Hình vẽ là thí nghiệm kinh điển của Faraday (1831): một cuộn dây nối với điện kế và một thanh nam châm được đẩy vào cuộn dây. Kim điện kế **chỉ lệch khi nam châm đang chuyển động**; nam châm nằm yên trong cuộn dây thì không có gì. Đó là hiện tượng **cảm ứng điện từ**, và cụm từ "under some conditions" (trong một số điều kiện) trên slide chính là nội dung cả chương: điều kiện là từ thông qua mạch phải **biến thiên**. Danh mục bên trái là kế hoạch của bài: từ thông, định luật Faraday, định luật Lenz, điện trường cảm ứng, độ tự cảm, tự cảm và hỗ cảm.""", 2),

S(42, ("Demonstration: a loop above an induction cooker", "Minh họa: vòng dây trên bếp từ"),
  r"""A still from a demonstration: a loop of a few turns of thin enamelled copper wire is held above an induction cooker. The cooker's coil carries an alternating current of tens of kilohertz, so the magnetic field above the glass changes very fast and an emf appears in the loop although nothing touches it; if the two ends are joined to a small lamp or LED, it lights up. The cooker heats a pan the same way: currents are induced in the metal bottom of the pan.""",
  r"""Một khung hình trích từ video minh họa: một vòng gồm vài vòng dây đồng mảnh có lớp men cách điện được cầm phía trên bếp từ. Cuộn dây trong bếp có dòng điện xoay chiều tần số vài chục kilohertz, nên từ trường phía trên mặt kính biến thiên rất nhanh và trong vòng dây xuất hiện suất điện động dù không có gì chạm vào nó; nếu nối hai đầu dây với một bóng đèn nhỏ hoặc LED thì đèn sáng. Bếp từ làm nóng nồi cũng theo cách này: dòng điện cảm ứng xuất hiện trong đáy kim loại của nồi.""", 1),

S(43, ("Induction experiments: what makes the emf", "Các thí nghiệm cảm ứng: điều gì tạo ra suất điện động"),
  r"""Five panels, one coil and a galvanometer. (a) The N pole is pushed into the coil: a current $I$ flows and the needle swings one way. (b) The N pole is pulled out: the current reverses. (c) The S pole is pushed in: same direction as (b). (d) The S pole is pulled out: same direction as (a). (e) The magnet is at rest: $I=0$. The four check marks summarise: an **emf** appears whenever the magnet and the coil move **relative** to each other (moving the coil instead of the magnet gives the same emf), the faster the motion the larger the emf, and no motion means no emf. Ask the class what is common to all the cases with a current: the number of field lines through the coil is changing. That is the idea of flux on the next slide.""",
  r"""Năm hình, một cuộn dây và một điện kế. (a) Cực N được đẩy vào cuộn dây: có dòng điện $I$ và kim lệch về một phía. (b) Cực N được rút ra: dòng điện đổi chiều. (c) Cực S được đẩy vào: cùng chiều với (b). (d) Cực S được rút ra: cùng chiều với (a). (e) Nam châm đứng yên: $I=0$. Bốn dấu tích tóm tắt: **suất điện động** xuất hiện khi nam châm và cuộn dây chuyển động **tương đối** với nhau (di chuyển cuộn dây thay vì nam châm cũng cho cùng suất điện động), chuyển động càng nhanh thì suất điện động càng lớn, và không chuyển động thì không có suất điện động. Hãy hỏi lớp điểm chung của mọi trường hợp có dòng điện: số đường sức từ đi qua cuộn dây đang thay đổi. Đó là ý tưởng của từ thông ở slide sau.""", 2,
  ex=[E(r"""Use the five panels of slide 43. (i) Which panel gives a current in the same direction as panel (a)? (ii) In panel (e), the coil is now lowered onto the stationary magnet. Is there a current, and in which direction? (iii) The magnet of panel (a) is pushed in twice as fast over the same distance. What happens to the emf and to the total charge that flows through the galvanometer?""",
        r"""Dùng năm hình ở slide 43. (i) Hình nào cho dòng điện cùng chiều với hình (a)? (ii) Ở hình (e), bây giờ hạ cuộn dây xuống phía nam châm đứng yên. Có dòng điện không, chiều nào? (iii) Nam châm ở hình (a) được đẩy vào nhanh gấp đôi trên cùng quãng đường. Suất điện động và tổng điện tích chạy qua điện kế thay đổi thế nào?""",
        (r"""(i) panel (d); (ii) yes, same direction as (a); (iii) emf about twice as large, same total charge""", r"""(i) hình (d); (ii) có, cùng chiều với (a); (iii) suất điện động lớn gần gấp đôi, tổng điện tích không đổi"""),
        r"""(i) The field of the magnet points out of the N pole and into the S pole. In (a) the upward flux through the coil increases. In (d) the S pole is on top, so the flux is downward, and it decreases as the magnet leaves. An increase of upward flux and a decrease of downward flux are the same change, so (a) and (d) give the same current. (b) and (c) give the opposite current.

(ii) Only the relative motion matters: lowering the coil onto the N pole is the same as pushing the N pole into the coil, so the current is as in (a).

(iii) The same flux change $\Delta\Phi$ now happens in half the time, so by Faraday's law the emf is about twice as large. The total charge is $q=\int I\,dt=\frac{N\Delta\Phi}{R}$: it depends on $\Delta\Phi$ only, not on the speed, so it stays the same (a larger current for a shorter time).""",
        r"""(i) Từ trường của nam châm đi ra từ cực N và đi vào cực S. Ở (a) từ thông hướng lên qua cuộn dây tăng. Ở (d) cực S ở trên nên từ thông hướng xuống, và nó giảm khi nam châm rời đi. Từ thông hướng lên tăng và từ thông hướng xuống giảm là cùng một sự biến thiên, nên (a) và (d) cho cùng chiều dòng điện. (b) và (c) cho dòng điện ngược chiều.

(ii) Chỉ chuyển động tương đối là quan trọng: hạ cuộn dây xuống cực N cũng như đẩy cực N vào cuộn dây, nên dòng điện có chiều như ở (a).

(iii) Cùng độ biến thiên từ thông $\Delta\Phi$ nhưng xảy ra trong một nửa thời gian, nên theo định luật Faraday suất điện động lớn gần gấp đôi. Tổng điện tích là $q=\int I\,dt=\frac{N\Delta\Phi}{R}$: nó chỉ phụ thuộc $\Delta\Phi$, không phụ thuộc tốc độ, nên không đổi (dòng lớn hơn trong thời gian ngắn hơn).""",
        chk=None)]),

S(44, ("Magnetic flux", "Từ thông"),
  r"""To make the experiments quantitative we need the **magnetic flux** $\Phi_B$ through a surface bounded by the circuit. Cut the surface into small elements $d\vec A$: each is a vector normal to the element, of magnitude $dA$. Then $\Phi_B=\int\vec B\cdot d\vec A=\int B\,dA\cos\theta$ (the slide's $\vec Bd\vec A$ is a dot product). For a uniform field and a flat loop, $\Phi_B=BA\cos\theta=B_\perp A$, as in the figure: only the component of $\vec B$ along the normal counts. The unit is the **weber**, $1\ \text{Wb}=1\ \text{T}\cdot\text{m}^2$. Classic mistake: $\theta$ is the angle between $\vec B$ and the **normal** to the area, not the angle with the plane. The flux is largest ($BA$) when $\vec B$ is perpendicular to the loop and zero when $\vec B$ lies in the plane of the loop. For a coil of $N$ turns the total flux (flux linkage) is $N\Phi_B$.""",
  r"""Để định lượng các thí nghiệm, ta cần **từ thông** $\Phi_B$ qua một mặt giới hạn bởi mạch điện. Chia mặt thành các phần tử nhỏ $d\vec A$: mỗi phần tử là một vectơ vuông góc với phần tử diện tích, có độ lớn $dA$. Khi đó $\Phi_B=\int\vec B\cdot d\vec A=\int B\,dA\cos\theta$ (ký hiệu $\vec Bd\vec A$ trên slide là tích vô hướng). Với từ trường đều và vòng dây phẳng, $\Phi_B=BA\cos\theta=B_\perp A$, như trên hình: chỉ thành phần của $\vec B$ theo pháp tuyến được tính. Đơn vị là **weber**, $1\ \text{Wb}=1\ \text{T}\cdot\text{m}^2$. Lỗi kinh điển: $\theta$ là góc giữa $\vec B$ và **pháp tuyến** của mặt, không phải góc với mặt phẳng. Từ thông lớn nhất ($BA$) khi $\vec B$ vuông góc với vòng dây và bằng 0 khi $\vec B$ nằm trong mặt phẳng vòng dây. Với cuộn dây $N$ vòng, từ thông toàn phần (từ thông móc vòng) là $N\Phi_B$.""", 3,
  why=(r"""Every Faraday's-law problem starts by writing $\Phi_B(t)$. Most lost marks come from the angle (normal versus plane), from areas left in cm² instead of m², and from forgetting the factor $N$.""",
       r"""Mọi bài toán định luật Faraday đều bắt đầu bằng việc viết $\Phi_B(t)$. Phần lớn điểm bị mất là do góc (pháp tuyến hay mặt phẳng), do để diện tích ở cm² thay vì m², và do quên thừa số $N$."""),
  ex=[E(r"""A circular loop of radius $5.0$ cm is in a uniform magnetic field $B=0.20$ T. The field makes an angle of $60^\circ$ with the **plane** of the loop. Find the magnetic flux through the loop.""",
        r"""Một vòng dây tròn bán kính $5.0$ cm đặt trong từ trường đều $B=0.20$ T. Từ trường hợp với **mặt phẳng** vòng dây một góc $60^\circ$. Tính từ thông qua vòng dây.""",
        r"""$\Phi_B\approx1.36\times10^{-3}\ \text{Wb}$""",
        r"""The angle in $\Phi_B=BA\cos\theta$ is measured from the normal: $\theta=90^\circ-60^\circ=30^\circ$.

Area: $A=\pi(0.050\ \text{m})^2=7.85\times10^{-3}\ \text{m}^2$.

$\Phi_B=0.20\times7.85\times10^{-3}\times\cos30^\circ=1.36\times10^{-3}\ \text{Wb}$.

Trap: using $\cos60^\circ$ gives $0.785\times10^{-3}$ Wb, which is wrong.""",
        r"""Góc trong $\Phi_B=BA\cos\theta$ được đo từ pháp tuyến: $\theta=90^\circ-60^\circ=30^\circ$.

Diện tích: $A=\pi(0.050\ \text{m})^2=7.85\times10^{-3}\ \text{m}^2$.

$\Phi_B=0.20\times7.85\times10^{-3}\times\cos30^\circ=1.36\times10^{-3}\ \text{Wb}$.

Bẫy: dùng $\cos60^\circ$ sẽ cho $0.785\times10^{-3}$ Wb, là sai.""",
        chk="rel(0.20*pi*0.05**2*cos(30*pi/180), 1.36e-3, 1e-2)"),
      E(r"""A long straight wire carries $I=20$ A. A rectangular loop lies in the same plane, with its $30$ cm sides parallel to the wire; the near side is $2.0$ cm and the far side $12$ cm from the wire. Find the magnetic flux through the loop. Use $B=\mu_0I/(2\pi r)$ (slide 52). (cf. Halliday ch. 30, flux of a non-uniform field)""",
        r"""Một dây dẫn thẳng dài mang dòng $I=20$ A. Một khung chữ nhật nằm trong cùng mặt phẳng, cạnh dài $30$ cm song song với dây; cạnh gần cách dây $2.0$ cm và cạnh xa cách dây $12$ cm. Tính từ thông qua khung. Dùng $B=\mu_0I/(2\pi r)$ (slide 52). (xem Halliday ch. 30, từ thông của từ trường không đều)""",
        r"""$\Phi_B=\dfrac{\mu_0Ib}{2\pi}\ln\dfrac{r_2}{r_1}\approx2.15\times10^{-6}\ \text{Wb}$""",
        r"""The field is perpendicular to the loop but not uniform, so we must integrate. Take a thin strip at distance $r$, of width $dr$ and length $b=0.30$ m: $d\Phi=B\,b\,dr=\frac{\mu_0I}{2\pi r}b\,dr$.

$\Phi_B=\frac{\mu_0Ib}{2\pi}\int_{0.02}^{0.12}\frac{dr}{r}=\frac{\mu_0Ib}{2\pi}\ln\frac{0.12}{0.02}=(2\times10^{-7})(20)(0.30)\ln6$.

$\Phi_B=1.2\times10^{-6}\times1.792=2.15\times10^{-6}\ \text{Wb}$.

Trap: $BA$ with the field at the centre of the loop is not correct, because $B$ varies as $1/r$.""",
        r"""Từ trường vuông góc với khung nhưng không đều, nên phải tích phân. Lấy một dải mỏng ở khoảng cách $r$, bề rộng $dr$, dài $b=0.30$ m: $d\Phi=B\,b\,dr=\frac{\mu_0I}{2\pi r}b\,dr$.

$\Phi_B=\frac{\mu_0Ib}{2\pi}\int_{0.02}^{0.12}\frac{dr}{r}=\frac{\mu_0Ib}{2\pi}\ln\frac{0.12}{0.02}=(2\times10^{-7})(20)(0.30)\ln6$.

$\Phi_B=1.2\times10^{-6}\times1.792=2.15\times10^{-6}\ \text{Wb}$.

Bẫy: lấy $BA$ với từ trường tại tâm khung là không đúng, vì $B$ thay đổi theo $1/r$.""",
        chk=["rel(MU0*20*0.30/(2*pi)*log(6), 2.15e-6, 1e-2)",
             "rel(N(Integral(MU0*20*0.30/(2*pi*r), (r, 0.02, 0.12))), 2.15e-6, 1e-2)"])]),

S(45, ("Faraday's law of induction", "Định luật cảm ứng Faraday"),
  r"""**Faraday's law**: the emf induced in a circuit equals minus the rate of change of the magnetic flux through it, $\varepsilon=-\frac{d\Phi_B}{dt}$. For a coil of $N$ turns every turn adds the same emf, so $\varepsilon=-N\frac{d\Phi_B}{dt}$. With $\Phi_B=BA\cos\phi$ the flux can change in three ways: change $B$ (move a magnet, change a current), change the area $A$ (a rod sliding on rails, $\varepsilon=BLv$), or change the angle (the figure: a coil turned by hand between the N and S poles). In the figure the angle grows as $\phi=\omega t$, so $\Phi_B=BA\cos\omega t$ and $\varepsilon=NBA\omega\sin\omega t$: an **alternating** emf, taken out through slip rings and carbon brushes. This is the AC generator. Units: $1\ \text{Wb/s}=1\ \text{V}$. Method: write $\Phi_B(t)$ first, differentiate, then put in the numbers; the minus sign gives the direction (Lenz, next slide), and for magnitudes we drop it.

Notes on the slide: the formula $\varepsilon=-\frac{d(BA\cos\phi)}{dt}$ is for one turn (multiply by $N$ for a coil), the angle is called $\phi$ in the formula and $\theta$ in the remark (same angle, between $\vec B$ and the normal), and the last line is cut off: it should read "angle $\theta$ between $\vec B$ and the normal of the loop".""",
  r"""**Định luật Faraday**: suất điện động cảm ứng trong một mạch bằng trừ tốc độ biến thiên của từ thông qua mạch, $\varepsilon=-\frac{d\Phi_B}{dt}$. Với cuộn dây $N$ vòng, mỗi vòng góp cùng một suất điện động, nên $\varepsilon=-N\frac{d\Phi_B}{dt}$. Với $\Phi_B=BA\cos\phi$, từ thông có thể thay đổi theo ba cách: thay đổi $B$ (di chuyển nam châm, thay đổi dòng điện), thay đổi diện tích $A$ (thanh dẫn trượt trên ray, $\varepsilon=BLv$), hoặc thay đổi góc (hình vẽ: khung dây được quay bằng tay giữa hai cực N và S). Trên hình góc tăng theo $\phi=\omega t$, nên $\Phi_B=BA\cos\omega t$ và $\varepsilon=NBA\omega\sin\omega t$: một suất điện động **xoay chiều**, được lấy ra qua vành trượt và chổi than. Đó là máy phát điện xoay chiều. Đơn vị: $1\ \text{Wb/s}=1\ \text{V}$. Phương pháp: viết $\Phi_B(t)$ trước, lấy đạo hàm, rồi mới thay số; dấu trừ cho biết chiều (định luật Lenz, slide sau), còn khi tính độ lớn ta bỏ dấu trừ.

Lưu ý về slide: công thức $\varepsilon=-\frac{d(BA\cos\phi)}{dt}$ là cho một vòng (nhân với $N$ cho cuộn dây), góc được gọi là $\phi$ trong công thức và $\theta$ trong phần nhận xét (cùng một góc, giữa $\vec B$ và pháp tuyến), và dòng cuối bị cắt mất: phải đọc là "góc $\theta$ giữa $\vec B$ và pháp tuyến của vòng dây".""", 3,
  why=(r"""Faraday's law is the centre of the chapter and of the magnetism part of the final exam. The four exercises below are the four standard exam situations; the typical mistake is to substitute the time before differentiating, or to forget $N$.""",
       r"""Định luật Faraday là trung tâm của chương và của phần từ học trong đề thi cuối kỳ. Bốn bài tập dưới đây là bốn tình huống thi chuẩn; lỗi điển hình là thay thời gian vào trước khi lấy đạo hàm, hoặc quên $N$."""),
  ex=[E(r"""A coil of $100$ turns and radius $2.0$ cm has a resistance of $5.0\ \Omega$. A uniform magnetic field perpendicular to its plane increases steadily from $0$ to $0.50$ T in $0.10$ s. Find the induced emf and the induced current.""",
        r"""Một cuộn dây $100$ vòng, bán kính $2.0$ cm, có điện trở $5.0\ \Omega$. Một từ trường đều vuông góc với mặt phẳng cuộn dây tăng đều từ $0$ đến $0.50$ T trong $0.10$ s. Tính suất điện động cảm ứng và dòng điện cảm ứng.""",
        r"""$|\varepsilon|\approx0.628\ \text{V}$, $I\approx0.126\ \text{A}$""",
        r"""Area of one turn: $A=\pi(0.020)^2=1.257\times10^{-3}\ \text{m}^2$. Rate: $\frac{dB}{dt}=\frac{0.50}{0.10}=5.0\ \text{T/s}$.

$|\varepsilon|=NA\frac{dB}{dt}=100\times1.257\times10^{-3}\times5.0=0.628\ \text{V}$.

$I=\frac{|\varepsilon|}{R}=\frac{0.628}{5.0}=0.126\ \text{A}$.""",
        r"""Diện tích một vòng: $A=\pi(0.020)^2=1.257\times10^{-3}\ \text{m}^2$. Tốc độ biến thiên: $\frac{dB}{dt}=\frac{0.50}{0.10}=5.0\ \text{T/s}$.

$|\varepsilon|=NA\frac{dB}{dt}=100\times1.257\times10^{-3}\times5.0=0.628\ \text{V}$.

$I=\frac{|\varepsilon|}{R}=\frac{0.628}{5.0}=0.126\ \text{A}$.""",
        chk=["rel(100*pi*0.020**2*0.50/0.10, 0.628, 1e-2)", "rel(100*pi*0.020**2*0.50/0.10/5.0, 0.126, 1e-2)"]),
      E(r"""A long solenoid has $200$ turns per cm and carries $2.0$ A. A coil of $100$ turns and diameter $2.0$ cm sits at its centre, on the same axis. The solenoid current is reduced to zero at a steady rate in $20$ ms. Find the magnitude of the emf induced in the coil. (cf. Halliday Sample Problem 30.01, numbers changed)""",
        r"""Một ống dây dài có $200$ vòng mỗi cm và mang dòng $2.0$ A. Một cuộn dây $100$ vòng, đường kính $2.0$ cm đặt ở giữa ống dây, cùng trục. Dòng trong ống dây giảm đều về 0 trong $20$ ms. Tính độ lớn suất điện động cảm ứng trong cuộn dây. (xem Halliday Sample Problem 30.01, đã đổi số)""",
        r"""$|\varepsilon|\approx7.9\times10^{-2}\ \text{V}=79\ \text{mV}$""",
        r"""$n=200\ \text{turns/cm}=2.0\times10^4\ \text{m}^{-1}$. Field inside the solenoid: $B=\mu_0ni=(4\pi\times10^{-7})(2.0\times10^4)(2.0)=5.03\times10^{-2}\ \text{T}$.

The flux goes through the **coil's** area, not the solenoid's: $A=\pi(0.010)^2=3.14\times10^{-4}\ \text{m}^2$, so $\Phi_i=BA=1.58\times10^{-5}\ \text{Wb}$ and $\Phi_f=0$.

$|\varepsilon|=N\frac{|\Delta\Phi|}{\Delta t}=100\times\frac{1.58\times10^{-5}}{0.020}=7.9\times10^{-2}\ \text{V}=79\ \text{mV}$.""",
        r"""$n=200\ \text{vòng/cm}=2.0\times10^4\ \text{m}^{-1}$. Từ trường trong ống dây: $B=\mu_0ni=(4\pi\times10^{-7})(2.0\times10^4)(2.0)=5.03\times10^{-2}\ \text{T}$.

Từ thông đi qua diện tích của **cuộn dây nhỏ**, không phải của ống dây: $A=\pi(0.010)^2=3.14\times10^{-4}\ \text{m}^2$, nên $\Phi_i=BA=1.58\times10^{-5}\ \text{Wb}$ và $\Phi_f=0$.

$|\varepsilon|=N\frac{|\Delta\Phi|}{\Delta t}=100\times\frac{1.58\times10^{-5}}{0.020}=7.9\times10^{-2}\ \text{V}=79\ \text{mV}$.""",
        chk="rel(100*MU0*2.0e4*2.0*pi*0.010**2/0.020, 0.079, 1e-2)"),
      E(r"""A metal rod of length $L=40$ cm slides at constant speed $v=5.0$ m/s on two parallel rails joined by a resistor $R=2.0\ \Omega$. A uniform field $B=0.60$ T is perpendicular to the plane of the rails. Find (a) the emf, (b) the current, (c) the magnetic force on the rod, (d) the power needed to keep it moving, and compare with the power dissipated in $R$. (cf. Young and Freedman ch. 29, slidewire generator)""",
        r"""Một thanh kim loại dài $L=40$ cm trượt đều với vận tốc $v=5.0$ m/s trên hai thanh ray song song nối với điện trở $R=2.0\ \Omega$. Từ trường đều $B=0.60$ T vuông góc với mặt phẳng ray. Tính (a) suất điện động, (b) dòng điện, (c) lực từ tác dụng lên thanh, (d) công suất cần để giữ thanh chuyển động, và so sánh với công suất tỏa nhiệt trên $R$. (xem Young and Freedman ch. 29, máy phát thanh trượt)""",
        (r"""(a) $1.2$ V; (b) $0.60$ A; (c) $0.144$ N, opposing the motion; (d) $0.72$ W $=I^2R$""", r"""(a) $1.2$ V; (b) $0.60$ A; (c) $0.144$ N, cản trở chuyển động; (d) $0.72$ W $=I^2R$"""),
        r"""(a) If $x$ is the position of the rod, the area of the circuit is $Lx$ and $\Phi_B=BLx$. Then $|\varepsilon|=\frac{d\Phi_B}{dt}=BL\frac{dx}{dt}=BLv=0.60\times0.40\times5.0=1.2\ \text{V}$.

(b) $I=\frac{\varepsilon}{R}=\frac{1.2}{2.0}=0.60\ \text{A}$.

(c) $F=ILB=0.60\times0.40\times0.60=0.144\ \text{N}$. By Lenz's law it opposes the motion (magnetic braking).

(d) To keep $v$ constant we must push with $0.144$ N: $P=Fv=0.144\times5.0=0.72\ \text{W}$. Heat in the resistor: $I^2R=0.60^2\times2.0=0.72\ \text{W}$. The two are equal: the mechanical work becomes electrical energy, then heat.""",
        r"""(a) Gọi $x$ là vị trí của thanh, diện tích mạch là $Lx$ và $\Phi_B=BLx$. Khi đó $|\varepsilon|=\frac{d\Phi_B}{dt}=BL\frac{dx}{dt}=BLv=0.60\times0.40\times5.0=1.2\ \text{V}$.

(b) $I=\frac{\varepsilon}{R}=\frac{1.2}{2.0}=0.60\ \text{A}$.

(c) $F=ILB=0.60\times0.40\times0.60=0.144\ \text{N}$. Theo định luật Lenz, lực này cản trở chuyển động (phanh từ).

(d) Để giữ $v$ không đổi ta phải đẩy với lực $0.144$ N: $P=Fv=0.144\times5.0=0.72\ \text{W}$. Nhiệt tỏa ra trên điện trở: $I^2R=0.60^2\times2.0=0.72\ \text{W}$. Hai giá trị bằng nhau: công cơ học chuyển thành điện năng, rồi thành nhiệt.""",
        chk=["rel(0.60*0.40*5.0, 1.2, 1e-3)", "rel(0.60*0.40*5.0/2.0, 0.60, 1e-3)",
             "rel(0.60*0.40*5.0/2.0*0.40*0.60, 0.144, 1e-3)", "rel(0.144*5.0, 0.72, 1e-3)", "rel(0.60**2*2.0, 0.72, 1e-3)"]),
      E(r"""A generator like the one in the figure has a rectangular coil of $100$ turns, $10$ cm $\times$ $20$ cm, turning at $50$ revolutions per second in a uniform field $B=0.40$ T. Find the maximum emf. At which position of the coil is the emf maximum?""",
        r"""Một máy phát giống như trên hình có khung dây chữ nhật $100$ vòng, kích thước $10$ cm $\times$ $20$ cm, quay $50$ vòng mỗi giây trong từ trường đều $B=0.40$ T. Tính suất điện động cực đại. Ở vị trí nào của khung thì suất điện động cực đại?""",
        (r"""$\varepsilon_{max}=NBA\omega\approx251\ \text{V}$, when the plane of the coil is parallel to $\vec B$""", r"""$\varepsilon_{max}=NBA\omega\approx251\ \text{V}$, khi mặt phẳng khung song song với $\vec B$"""),
        r"""$A=0.10\times0.20=0.020\ \text{m}^2$, $\omega=2\pi f=2\pi\times50=314\ \text{rad/s}$.

$\Phi_B=BA\cos\omega t$, so $\varepsilon=-N\frac{d\Phi_B}{dt}=NBA\omega\sin\omega t$.

$\varepsilon_{max}=NBA\omega=100\times0.40\times0.020\times314=251\ \text{V}$.

The maximum occurs when $\sin\omega t=\pm1$, i.e. $\cos\omega t=0$: the flux is **zero**, the plane of the coil is parallel to $\vec B$, and the flux is changing fastest. When the flux is largest, the emf is zero.""",
        r"""$A=0.10\times0.20=0.020\ \text{m}^2$, $\omega=2\pi f=2\pi\times50=314\ \text{rad/s}$.

$\Phi_B=BA\cos\omega t$, nên $\varepsilon=-N\frac{d\Phi_B}{dt}=NBA\omega\sin\omega t$.

$\varepsilon_{max}=NBA\omega=100\times0.40\times0.020\times314=251\ \text{V}$.

Cực đại xảy ra khi $\sin\omega t=\pm1$, tức $\cos\omega t=0$: từ thông **bằng 0**, mặt phẳng khung song song với $\vec B$, và từ thông biến thiên nhanh nhất. Khi từ thông lớn nhất thì suất điện động bằng 0.""",
        chk="rel(100*0.40*0.020*2*pi*50, 251, 1e-2)")]),

S(46, ("Lenz's law", "Định luật Lenz"),
  r"""Faraday's law gives the size of the emf; **Lenz's law** gives its direction: the induced current flows so that **its own** magnetic field $\vec B_{ind}$ opposes the **change** of flux that produced it. Top figure: the N pole approaches the ring with velocity $\vec v$; the flux through the ring (to the right) increases, so $\vec B_{ind}$ inside the ring points to the left, toward the magnet. Seen from the magnet the current is counterclockwise, and the face of the ring is a north pole that repels the magnet. Bottom figure: the magnet moves away, the flux decreases, $\vec B_{ind}$ points to the right (along the magnet's field) and the ring attracts the magnet. Either way you must push or pull, and that work becomes the electrical energy: Lenz's law is energy conservation, and it is the minus sign in Faraday's law. Recipe:
- find the direction of $\vec B$ through the loop;
- decide whether the flux increases or decreases;
- $\vec B_{ind}$ is opposite to $\vec B$ if the flux increases, along $\vec B$ if it decreases;
- the right-hand rule turns $\vec B_{ind}$ into the direction of the current.

Classic mistake: the induced field opposes the **change**, not the field itself. Note: the box on the slide writes "Len's law"; the name is Lenz (Heinrich Lenz, 1834).""",
  r"""Định luật Faraday cho độ lớn của suất điện động; **định luật Lenz** cho chiều của nó: dòng điện cảm ứng có chiều sao cho từ trường **do chính nó** sinh ra, $\vec B_{ind}$, chống lại **sự biến thiên** của từ thông đã sinh ra nó. Hình trên: cực N tiến lại gần vòng dây với vận tốc $\vec v$; từ thông qua vòng (hướng sang phải) tăng, nên $\vec B_{ind}$ bên trong vòng hướng sang trái, về phía nam châm. Nhìn từ phía nam châm, dòng điện chạy ngược chiều kim đồng hồ, và mặt vòng dây đối diện nam châm là một cực bắc, đẩy nam châm ra. Hình dưới: nam châm ra xa, từ thông giảm, $\vec B_{ind}$ hướng sang phải (cùng chiều từ trường của nam châm) và vòng dây hút nam châm lại. Trong cả hai trường hợp ta đều phải đẩy hoặc kéo, và công đó chuyển thành điện năng: định luật Lenz chính là bảo toàn năng lượng, và là dấu trừ trong định luật Faraday. Các bước:
- xác định chiều của $\vec B$ qua vòng dây;
- xét từ thông tăng hay giảm;
- $\vec B_{ind}$ ngược chiều $\vec B$ nếu từ thông tăng, cùng chiều $\vec B$ nếu từ thông giảm;
- quy tắc bàn tay phải chuyển chiều $\vec B_{ind}$ thành chiều dòng điện.

Lỗi kinh điển: từ trường cảm ứng chống lại **sự biến thiên**, không phải chống lại chính từ trường. Lưu ý: khung trên slide viết "Len's law"; tên đúng là Lenz (Heinrich Lenz, 1834).""", 3,
  why=(r"""Every exam has a direction question (current clockwise or counterclockwise, attraction or repulsion). Lenz's law also explains magnetic braking and why induction never gives free energy.""",
       r"""Đề thi nào cũng có câu hỏi về chiều (dòng điện cùng hay ngược chiều kim đồng hồ, hút hay đẩy). Định luật Lenz cũng giải thích phanh từ và vì sao cảm ứng không bao giờ cho năng lượng miễn phí."""),
  ex=[E(r"""In the top figure of slide 46, the N pole moves toward the ring. (a) Seen from the magnet, is the induced current clockwise or counterclockwise? (b) Does the ring attract or repel the magnet? (c) Same questions for the bottom figure, where the magnet moves away.""",
        r"""Ở hình trên của slide 46, cực N tiến lại gần vòng dây. (a) Nhìn từ phía nam châm, dòng điện cảm ứng cùng hay ngược chiều kim đồng hồ? (b) Vòng dây hút hay đẩy nam châm? (c) Trả lời các câu tương tự cho hình dưới, khi nam châm đi ra xa.""",
        (r"""(a) counterclockwise; (b) repels; (c) clockwise, attracts""", r"""(a) ngược chiều kim đồng hồ; (b) đẩy; (c) cùng chiều kim đồng hồ, hút"""),
        r"""(a) The magnet's field goes out of the N pole, through the ring, away from the magnet. As the magnet approaches, this flux increases, so $\vec B_{ind}$ inside the ring points back toward the magnet, i.e. toward the observer. A current that makes a field toward the observer is counterclockwise (right-hand rule).

(b) The ring's face toward the magnet is a north pole (field lines leave it), facing the N pole of the magnet: they repel.

(c) The flux decreases, so $\vec B_{ind}$ points away from the magnet: the current is clockwise seen from the magnet, the near face is a south pole, and the ring attracts the magnet. In both cases the ring opposes the motion.""",
        r"""(a) Từ trường của nam châm đi ra từ cực N, xuyên qua vòng dây, hướng ra xa nam châm. Khi nam châm tiến lại gần, từ thông này tăng, nên $\vec B_{ind}$ bên trong vòng dây hướng ngược về phía nam châm, tức là về phía người quan sát. Dòng điện tạo ra từ trường hướng về người quan sát thì chạy ngược chiều kim đồng hồ (quy tắc bàn tay phải).

(b) Mặt vòng dây đối diện nam châm là cực bắc (đường sức đi ra từ đó), đối diện với cực N của nam châm: chúng đẩy nhau.

(c) Từ thông giảm, nên $\vec B_{ind}$ hướng ra xa nam châm: nhìn từ nam châm dòng điện chạy cùng chiều kim đồng hồ, mặt gần là cực nam, và vòng dây hút nam châm. Trong cả hai trường hợp vòng dây đều chống lại chuyển động.""",
        chk=None),
      E(r"""A square loop lies in the plane of the page. A uniform field points **into** the page in the left half of the page only. The loop, partly in the field, is pulled to the right, out of the field. (a) What is the direction of the induced current? (b) What is the direction of the magnetic force on the loop?""",
        r"""Một khung vuông nằm trong mặt phẳng trang giấy. Một từ trường đều hướng **vào** trang giấy, chỉ có ở nửa trái của trang. Khung, đang nằm một phần trong từ trường, bị kéo sang phải, ra khỏi từ trường. (a) Dòng điện cảm ứng có chiều nào? (b) Lực từ tác dụng lên khung có chiều nào?""",
        (r"""(a) clockwise; (b) to the left, opposing the pull""", r"""(a) cùng chiều kim đồng hồ; (b) hướng sang trái, cản trở lực kéo"""),
        r"""(a) The flux into the page decreases as the loop leaves the field. To oppose the decrease, $\vec B_{ind}$ inside the loop points into the page, which needs a **clockwise** current (right-hand rule).

(b) Only the left side is still in the field. Clockwise means the current goes **up** in the left side. $\vec F=I\vec L\times\vec B$ with $\vec L$ up and $\vec B$ into the page gives a force to the **left**. The forces on the top and bottom sides cancel. The loop is braked: you must do work to pull it out.""",
        r"""(a) Từ thông hướng vào trang giảm khi khung rời khỏi từ trường. Để chống lại sự giảm đó, $\vec B_{ind}$ bên trong khung hướng vào trang, cần một dòng điện chạy **cùng chiều kim đồng hồ** (quy tắc bàn tay phải).

(b) Chỉ cạnh trái còn nằm trong từ trường. Cùng chiều kim đồng hồ nghĩa là dòng điện ở cạnh trái chạy **lên trên**. $\vec F=I\vec L\times\vec B$ với $\vec L$ hướng lên và $\vec B$ hướng vào trang cho lực hướng sang **trái**. Lực trên cạnh trên và cạnh dưới triệt tiêu nhau. Khung bị hãm: ta phải tốn công để kéo nó ra.""",
        chk=None)]),

S(47, ("Induced electric field", "Điện trường cảm ứng"),
  r"""What pushes the charges round the ring? Nothing touches the wire, so it must be an **electric field**. Left figure: the falling magnet induces an emf $\xi_{ind}$, drawn as a battery, and a current $I_{ind}$ in the ring. Right figure: remove the wire. The changing magnetic field still creates an **induced electric field** $\vec E_{ind}$, whose lines are circles around the region of changing flux. The work of this field on a test charge $q_0$ carried once round a closed path is $W=\oint q_0\vec E_{ind}\cdot d\vec s$, and the emf is the work per unit charge, so $\oint\vec E_{ind}\cdot d\vec s=-\frac{d\Phi_B}{dt}$ (boxed). This is Faraday's law written with fields, one of the four Maxwell equations. The wire only gives the charges a path; the field is there anyway.

How to use it: for a uniform field changing inside a circle of radius $R$ (a long solenoid), symmetry makes $E$ the same all around a circle of radius $r$, so $E(2\pi r)=\pi r^2\left|\frac{dB}{dt}\right|$ gives $E=\frac r2\left|\frac{dB}{dt}\right|$ inside, and $E=\frac{R^2}{2r}\left|\frac{dB}{dt}\right|$ outside, where $B=0$ but the flux inside still changes. Small note: the box says "induces changing electric fields"; the induced field exists whenever $B$ changes, and it is steady if $B$ changes at a constant rate.""",
  r"""Cái gì đẩy các điện tích chạy quanh vòng dây? Không có gì chạm vào dây, nên đó phải là một **điện trường**. Hình trái: nam châm rơi xuống gây ra suất điện động $\xi_{ind}$, vẽ như một nguồn pin, và dòng điện $I_{ind}$ trong vòng dây. Hình phải: bỏ dây dẫn đi. Từ trường biến thiên vẫn tạo ra **điện trường cảm ứng** $\vec E_{ind}$, có đường sức là các đường tròn bao quanh vùng từ thông biến thiên. Công của điện trường này lên điện tích thử $q_0$ đi một vòng quanh đường kín là $W=\oint q_0\vec E_{ind}\cdot d\vec s$, và suất điện động là công trên một đơn vị điện tích, nên $\oint\vec E_{ind}\cdot d\vec s=-\frac{d\Phi_B}{dt}$ (công thức đóng khung). Đây là định luật Faraday viết bằng ngôn ngữ trường, một trong bốn phương trình Maxwell. Dây dẫn chỉ tạo đường đi cho điện tích; điện trường vẫn tồn tại khi không có dây.

Cách dùng: với từ trường đều biến thiên bên trong một hình tròn bán kính $R$ (ống dây dài), tính đối xứng làm $E$ như nhau trên toàn đường tròn bán kính $r$, nên $E(2\pi r)=\pi r^2\left|\frac{dB}{dt}\right|$ cho $E=\frac r2\left|\frac{dB}{dt}\right|$ ở bên trong, và $E=\frac{R^2}{2r}\left|\frac{dB}{dt}\right|$ ở bên ngoài, nơi $B=0$ nhưng từ thông bên trong vẫn biến thiên. Lưu ý nhỏ: khung chữ viết "induces changing electric fields" (sinh ra điện trường biến thiên); thực ra điện trường cảm ứng tồn tại khi $B$ biến thiên, và nó không đổi nếu $B$ biến thiên với tốc độ không đổi.""", 3,
  why=(r"""This is the field form of Faraday's law used for the induced field inside and outside a solenoid (a standard exam question), for eddy currents and, later, for electromagnetic waves.""",
       r"""Đây là dạng trường của định luật Faraday, dùng để tính điện trường cảm ứng bên trong và bên ngoài ống dây (một câu thi chuẩn), để hiểu dòng điện xoáy (dòng Foucault) và sau này là sóng điện từ."""),
  ex=[E(r"""A long solenoid of radius $R=4.0$ cm has a uniform field inside that increases at $0.050$ T/s. Find the magnitude of the induced electric field (a) at $r=2.0$ cm from the axis, (b) at $r=10$ cm from the axis. (c) What emf is induced in a coaxial circular wire of radius $2.0$ cm? (cf. Halliday Sample Problem 30.04)""",
        r"""Một ống dây dài bán kính $R=4.0$ cm có từ trường đều bên trong tăng với tốc độ $0.050$ T/s. Tính độ lớn điện trường cảm ứng (a) tại $r=2.0$ cm tính từ trục, (b) tại $r=10$ cm tính từ trục. (c) Suất điện động cảm ứng trong một vòng dây tròn đồng trục bán kính $2.0$ cm là bao nhiêu? (xem Halliday Sample Problem 30.04)""",
        r"""(a) $5.0\times10^{-4}$ V/m; (b) $4.0\times10^{-4}$ V/m; (c) $6.3\times10^{-5}$ V""",
        r"""Take a circle of radius $r$ on the axis. By symmetry $E$ is tangent and constant on it: $\oint\vec E\cdot d\vec s=E(2\pi r)=\left|\frac{d\Phi_B}{dt}\right|$.

(a) Inside, the circle encloses flux $\pi r^2B$: $E=\frac r2\frac{dB}{dt}=\frac{0.020}{2}\times0.050=5.0\times10^{-4}\ \text{V/m}$.

(b) Outside, only the area $\pi R^2$ carries flux: $E=\frac{R^2}{2r}\frac{dB}{dt}=\frac{0.040^2}{2\times0.10}\times0.050=4.0\times10^{-4}\ \text{V/m}$. There is an electric field where $B=0$.

(c) $\varepsilon=\pi r^2\frac{dB}{dt}=\pi(0.020)^2\times0.050=6.3\times10^{-5}\ \text{V}$, which is also $E(2\pi r)$ from (a).""",
        r"""Lấy một đường tròn bán kính $r$ có tâm trên trục. Do đối xứng, $E$ tiếp tuyến và không đổi trên đường tròn: $\oint\vec E\cdot d\vec s=E(2\pi r)=\left|\frac{d\Phi_B}{dt}\right|$.

(a) Bên trong, đường tròn bao từ thông $\pi r^2B$: $E=\frac r2\frac{dB}{dt}=\frac{0.020}{2}\times0.050=5.0\times10^{-4}\ \text{V/m}$.

(b) Bên ngoài, chỉ diện tích $\pi R^2$ có từ thông: $E=\frac{R^2}{2r}\frac{dB}{dt}=\frac{0.040^2}{2\times0.10}\times0.050=4.0\times10^{-4}\ \text{V/m}$. Có điện trường ở nơi $B=0$.

(c) $\varepsilon=\pi r^2\frac{dB}{dt}=\pi(0.020)^2\times0.050=6.3\times10^{-5}\ \text{V}$, cũng bằng $E(2\pi r)$ từ câu (a).""",
        chk=["rel(0.020/2*0.050, 5.0e-4, 1e-3)", "rel(0.040**2/(2*0.10)*0.050, 4.0e-4, 1e-3)",
             "rel(pi*0.020**2*0.050, 6.3e-5, 1e-2)", "rel(0.020/2*0.050*2*pi*0.020, pi*0.020**2*0.050, 1e-9)"])]),

S(48, ("Electrostatic field versus induced electric field", "Điện trường tĩnh và điện trường cảm ứng"),
  r"""The table compares the two kinds of electric field. The **electrostatic** field is created by charges, its lines start on positive charges and end on negative ones, and it is conservative: $\oint\vec E\cdot d\vec s=0$, so an electric potential $V$ can be defined. The **induced** field is created by a changing magnetic field, its lines are closed loops, and $\oint\vec E_{ind}\cdot d\vec s=-\frac{d\Phi_B}{dt}\neq0$: it is not conservative and has no potential (a "voltage between two points" would depend on the path). Both act on a charge with the same force $q\vec E$. Note two typos on the slide: "changes" in the second row means **charges**, and the first column should read $\oint\vec E\cdot d\vec s=0$ with the electrostatic field $\vec E$, not $\vec E_{ind}$.""",
  r"""Bảng so sánh hai loại điện trường. **Điện trường tĩnh** do điện tích sinh ra, đường sức bắt đầu ở điện tích dương và kết thúc ở điện tích âm, và là trường thế: $\oint\vec E\cdot d\vec s=0$, nên có thể định nghĩa điện thế $V$. **Điện trường cảm ứng** do từ trường biến thiên sinh ra, đường sức là các đường cong khép kín, và $\oint\vec E_{ind}\cdot d\vec s=-\frac{d\Phi_B}{dt}\neq0$: nó không phải trường thế và không có điện thế (một "hiệu điện thế giữa hai điểm" sẽ phụ thuộc đường đi). Cả hai tác dụng lên điện tích cùng một lực $q\vec E$. Lưu ý hai lỗi đánh máy trên slide: "changes" ở hàng thứ hai phải là **charges** (điện tích), và cột thứ nhất phải là $\oint\vec E\cdot d\vec s=0$ với điện trường tĩnh $\vec E$, không phải $\vec E_{ind}$.""", 2),

S(49, ("Inductance of a solenoid", "Độ tự cảm của ống dây"),
  r"""An **inductor** is a coil that sends a magnetic flux through itself. Its **inductance** is the flux linkage per unit current, $L=\frac{N\Phi_B}{I}$. For a long solenoid of $N$ turns, length $l$, cross-section $A$ and $n=N/l$ turns per metre: the field inside is $B=\mu_0nI$ (slide 39), the flux through one turn is $\Phi_B=BA$, the flux linkage is $N\Phi_B=nl\,\mu_0nAI$, and so $L=\mu_0n^2lA=\frac{\mu_0N^2A}{l}$. The current cancels: $L$ depends only on the geometry (and on the core: with an iron core $\mu_0$ is replaced by $\mu$, as the figure's $B=\mu nI$ suggests). Note $L\propto N^2$: twice the turns on the same length give four times the inductance. Unit: the **henry**, $1\ \text{H}=1\ \text{T}\cdot\text{m}^2/\text{A}=1\ \text{Wb/A}=1\ \text{V}\cdot\text{s/A}$. (The slide's "in side" means inside.)""",
  r"""**Cuộn cảm** là một cuộn dây tạo từ thông qua chính nó. **Độ tự cảm** của nó là từ thông toàn phần trên một đơn vị dòng điện, $L=\frac{N\Phi_B}{I}$. Với ống dây dài có $N$ vòng, chiều dài $l$, tiết diện $A$ và $n=N/l$ vòng trên mỗi mét: từ trường bên trong là $B=\mu_0nI$ (slide 39), từ thông qua một vòng là $\Phi_B=BA$, từ thông toàn phần là $N\Phi_B=nl\,\mu_0nAI$, và do đó $L=\mu_0n^2lA=\frac{\mu_0N^2A}{l}$. Dòng điện bị giản ước: $L$ chỉ phụ thuộc hình dạng (và lõi: với lõi sắt, $\mu_0$ được thay bằng $\mu$, như công thức $B=\mu nI$ trên hình gợi ý). Chú ý $L\propto N^2$: gấp đôi số vòng trên cùng chiều dài thì độ tự cảm tăng bốn lần. Đơn vị: **henry**, $1\ \text{H}=1\ \text{T}\cdot\text{m}^2/\text{A}=1\ \text{Wb/A}=1\ \text{V}\cdot\text{s/A}$. (Chữ "in side" trên slide nghĩa là "inside", bên trong.)""", 3,
  why=(r"""$L=\mu_0N^2A/l$ is the inductance formula asked in exams; it is used in every later formula ($\xi_L=-L\,di/dt$, $U=\frac12LI^2$, $\tau=L/R$). Typical mistakes: $N$ instead of $N^2$, $n$ confused with $N$, and the radius not squared.""",
       r"""$L=\mu_0N^2A/l$ là công thức độ tự cảm hay được hỏi trong đề thi; nó được dùng trong mọi công thức sau ($\xi_L=-L\,di/dt$, $U=\frac12LI^2$, $\tau=L/R$). Lỗi điển hình: dùng $N$ thay cho $N^2$, nhầm $n$ với $N$, và quên bình phương bán kính."""),
  ex=[E(r"""A solenoid has $500$ turns, length $25$ cm and radius $1.0$ cm (air core). (a) Find its inductance. (b) What is the inductance if the number of turns is doubled on the same length?""",
        r"""Một ống dây có $500$ vòng, dài $25$ cm, bán kính $1.0$ cm (lõi không khí). (a) Tính độ tự cảm. (b) Độ tự cảm bằng bao nhiêu nếu số vòng tăng gấp đôi trên cùng chiều dài?""",
        (r"""(a) $L\approx3.95\times10^{-4}\ \text{H}=0.395$ mH; (b) $1.58$ mH (four times larger)""", r"""(a) $L\approx3.95\times10^{-4}\ \text{H}=0.395$ mH; (b) $1.58$ mH (lớn gấp bốn lần)"""),
        r"""(a) $A=\pi(0.010)^2=3.14\times10^{-4}\ \text{m}^2$.

$L=\frac{\mu_0N^2A}{l}=\frac{(4\pi\times10^{-7})(500)^2(3.14\times10^{-4})}{0.25}=3.95\times10^{-4}\ \text{H}$.

(b) $L\propto N^2$, so $L'=4L=1.58\times10^{-3}\ \text{H}$.""",
        r"""(a) $A=\pi(0.010)^2=3.14\times10^{-4}\ \text{m}^2$.

$L=\frac{\mu_0N^2A}{l}=\frac{(4\pi\times10^{-7})(500)^2(3.14\times10^{-4})}{0.25}=3.95\times10^{-4}\ \text{H}$.

(b) $L\propto N^2$, nên $L'=4L=1.58\times10^{-3}\ \text{H}$.""",
        chk=["rel(MU0*500**2*pi*0.010**2/0.25, 3.95e-4, 1e-2)", "rel(MU0*1000**2*pi*0.010**2/0.25, 1.58e-3, 1e-2)"]),
      E(r"""A long solenoid has $100$ turns per cm and diameter $1.6$ cm. Find its inductance per unit length near its middle. (cf. Halliday ch. 30, module 30-4)""",
        r"""Một ống dây dài có $100$ vòng mỗi cm và đường kính $1.6$ cm. Tính độ tự cảm trên một đơn vị chiều dài ở gần giữa ống. (xem Halliday ch. 30, mục 30-4)""",
        (r"""$L/l=\mu_0n^2A\approx2.53\times10^{-2}\ \text{H/m}$, about $25$ mH per metre""", r"""$L/l=\mu_0n^2A\approx2.53\times10^{-2}\ \text{H/m}$, khoảng $25$ mH trên mỗi mét"""),
        r"""$n=100\ \text{turns/cm}=1.0\times10^4\ \text{m}^{-1}$, $A=\pi(0.008)^2=2.01\times10^{-4}\ \text{m}^2$.

$\frac Ll=\mu_0n^2A=(4\pi\times10^{-7})(1.0\times10^4)^2(2.01\times10^{-4})=2.53\times10^{-2}\ \text{H/m}$.

Trap: the radius is $0.8$ cm, not $1.6$ cm.""",
        r"""$n=100\ \text{vòng/cm}=1.0\times10^4\ \text{m}^{-1}$, $A=\pi(0.008)^2=2.01\times10^{-4}\ \text{m}^2$.

$\frac Ll=\mu_0n^2A=(4\pi\times10^{-7})(1.0\times10^4)^2(2.01\times10^{-4})=2.53\times10^{-2}\ \text{H/m}$.

Bẫy: bán kính là $0.8$ cm, không phải $1.6$ cm.""",
        chk="rel(MU0*(1.0e4)**2*pi*0.008**2, 2.53e-2, 1e-2)")]),

S(50, ("Self-induction", "Hiện tượng tự cảm"),
  r"""If the current in a coil changes, its own flux changes, so Faraday's law gives an emf in the coil itself: the **self-induced emf** $\xi_L=-\frac{d(N\Phi_B)}{dt}=-\frac{d(Li)}{dt}=-L\frac{di}{dt}$ (with $L$ constant). Lenz's law gives the polarity: in figure (a) the current increases and $\xi_L$ points **against** $i$; in figure (b) the current decreases and $\xi_L$ points **along** $i$, trying to keep it going. An inductor is the "inertia" of a circuit: it does not stop a current, it resists **changes** of current. This is why opening a switch in a circuit with a large coil gives a spark: a huge $di/dt$ gives a huge $\xi_L$.

Checkpoint 5 (Halliday): the emf in the coil points to the right. Ask the class which currents are possible; hint: a constant current gives no emf. The answer is the first exercise below. Energy (not on the slide, Halliday 30-7): to build up the current the source works against $\xi_L$, and the energy stored in the magnetic field is $U_B=\frac12Li^2$.""",
  r"""Nếu dòng điện trong cuộn dây thay đổi thì từ thông của chính nó thay đổi, nên định luật Faraday cho một suất điện động trong chính cuộn dây: **suất điện động tự cảm** $\xi_L=-\frac{d(N\Phi_B)}{dt}=-\frac{d(Li)}{dt}=-L\frac{di}{dt}$ (với $L$ không đổi). Định luật Lenz cho cực tính: ở hình (a) dòng điện tăng và $\xi_L$ hướng **ngược** $i$; ở hình (b) dòng điện giảm và $\xi_L$ hướng **cùng** $i$, cố duy trì dòng điện. Cuộn cảm là "quán tính" của mạch điện: nó không ngăn dòng điện, nó chống lại **sự thay đổi** của dòng điện. Vì vậy khi ngắt công tắc trong mạch có cuộn dây lớn sẽ có tia lửa điện: $di/dt$ rất lớn cho $\xi_L$ rất lớn.

Checkpoint 5 (Halliday): suất điện động trong cuộn dây hướng sang phải. Hỏi lớp những dòng điện nào có thể xảy ra; gợi ý: dòng điện không đổi thì không có suất điện động. Đáp án là bài tập đầu tiên bên dưới. Năng lượng (không có trên slide, Halliday 30-7): để tăng dòng điện, nguồn phải sinh công chống lại $\xi_L$, và năng lượng tích trữ trong từ trường là $U_B=\frac12Li^2$.""", 3,
  why=(r"""$\xi_L=-L\,di/dt$ and its polarity are asked directly, and they are the basis of RL circuits ($\tau=L/R$) and of the energy $\frac12Li^2$. Typical mistake: thinking that a large constant current gives a large self-induced emf.""",
       r"""$\xi_L=-L\,di/dt$ và cực tính của nó được hỏi trực tiếp, và là cơ sở của mạch RL ($\tau=L/R$) và năng lượng $\frac12Li^2$. Lỗi điển hình: nghĩ rằng dòng điện lớn không đổi sẽ cho suất điện động tự cảm lớn."""),
  ex=[E(r"""Checkpoint 5 of slide 50: the self-induced emf $\xi_L$ in the coil points to the right. Which of these can describe the current: (a) constant and rightward, (b) constant and leftward, (c) increasing and rightward, (d) decreasing and rightward, (e) increasing and leftward, (f) decreasing and leftward?""",
        r"""Checkpoint 5 ở slide 50: suất điện động tự cảm $\xi_L$ trong cuộn dây hướng sang phải. Trường hợp nào có thể mô tả dòng điện: (a) không đổi và hướng sang phải, (b) không đổi và hướng sang trái, (c) tăng và hướng sang phải, (d) giảm và hướng sang phải, (e) tăng và hướng sang trái, (f) giảm và hướng sang trái?""",
        (r"""(d) and (e)""", r"""(d) và (e)"""),
        r"""A constant current gives $di/dt=0$ and no emf, so (a) and (b) are out. The self-induced emf opposes the change: it points along the current when the current decreases, and against the current when it increases. An emf to the right therefore means a rightward current that decreases (d), or a leftward current that increases (e).""",
        r"""Dòng điện không đổi cho $di/dt=0$ và không có suất điện động, nên loại (a) và (b). Suất điện động tự cảm chống lại sự thay đổi: nó cùng chiều dòng điện khi dòng giảm, và ngược chiều dòng điện khi dòng tăng. Vậy suất điện động hướng sang phải nghĩa là dòng hướng sang phải đang giảm (d), hoặc dòng hướng sang trái đang tăng (e).""",
        chk=None),
      E(r"""A coil of inductance $12$ mH carries $2.0$ A. The circuit is opened and the current falls uniformly to zero in $4.0$ ms. Find the self-induced emf: its magnitude, and its direction relative to the current.""",
        r"""Một cuộn dây có độ tự cảm $12$ mH mang dòng $2.0$ A. Mạch bị ngắt và dòng điện giảm đều về 0 trong $4.0$ ms. Tính suất điện động tự cảm: độ lớn, và chiều so với dòng điện.""",
        (r"""$|\xi_L|=6.0$ V, in the same direction as the current""", r"""$|\xi_L|=6.0$ V, cùng chiều với dòng điện"""),
        r"""$\frac{di}{dt}=\frac{0-2.0}{4.0\times10^{-3}}=-500\ \text{A/s}$.

$\xi_L=-L\frac{di}{dt}=-(12\times10^{-3})(-500)=+6.0\ \text{V}$.

The positive sign means the emf acts **along** the current: it tries to keep the current flowing (Lenz). With a faster switch-off the emf is larger, hence the spark.""",
        r"""$\frac{di}{dt}=\frac{0-2.0}{4.0\times10^{-3}}=-500\ \text{A/s}$.

$\xi_L=-L\frac{di}{dt}=-(12\times10^{-3})(-500)=+6.0\ \text{V}$.

Dấu dương nghĩa là suất điện động tác dụng **cùng chiều** dòng điện: nó cố duy trì dòng điện (định luật Lenz). Ngắt mạch càng nhanh thì suất điện động càng lớn, do đó có tia lửa điện.""",
        chk="rel(-12e-3*(0 - 2.0)/4.0e-3, 6.0, 1e-3)"),
      E(r"""The solenoid of the first exercise on slide 49 ($N=500$, $l=25$ cm, radius $1.0$ cm, $L=0.395$ mH) carries $I=3.0$ A. Find the energy stored in its magnetic field using $U_B=\frac12LI^2$, and check it with the energy density $u_B=\frac{B^2}{2\mu_0}$ times the volume. (cf. Halliday ch. 30, modules 30-7 and 30-8)""",
        r"""Ống dây ở bài tập đầu tiên của slide 49 ($N=500$, $l=25$ cm, bán kính $1.0$ cm, $L=0.395$ mH) mang dòng $I=3.0$ A. Tính năng lượng tích trữ trong từ trường bằng $U_B=\frac12LI^2$, và kiểm tra lại bằng mật độ năng lượng $u_B=\frac{B^2}{2\mu_0}$ nhân với thể tích. (xem Halliday ch. 30, mục 30-7 và 30-8)""",
        r"""$U_B\approx1.78\times10^{-3}\ \text{J}=1.78$ mJ""",
        r"""$U_B=\frac12LI^2=\frac12(3.95\times10^{-4})(3.0)^2=1.78\times10^{-3}\ \text{J}$.

Check: $B=\mu_0\frac NlI=(4\pi\times10^{-7})\frac{500}{0.25}(3.0)=7.54\times10^{-3}\ \text{T}$, $u_B=\frac{B^2}{2\mu_0}=22.6\ \text{J/m}^3$.

Volume $V=Al=\pi(0.010)^2(0.25)=7.85\times10^{-5}\ \text{m}^3$, so $u_BV=1.78\times10^{-3}\ \text{J}$, the same.""",
        r"""$U_B=\frac12LI^2=\frac12(3.95\times10^{-4})(3.0)^2=1.78\times10^{-3}\ \text{J}$.

Kiểm tra: $B=\mu_0\frac NlI=(4\pi\times10^{-7})\frac{500}{0.25}(3.0)=7.54\times10^{-3}\ \text{T}$, $u_B=\frac{B^2}{2\mu_0}=22.6\ \text{J/m}^3$.

Thể tích $V=Al=\pi(0.010)^2(0.25)=7.85\times10^{-5}\ \text{m}^3$, nên $u_BV=1.78\times10^{-3}\ \text{J}$, trùng khớp.""",
        chk=["rel(0.5*(MU0*500**2*pi*0.010**2/0.25)*3.0**2, 1.78e-3, 1e-2)",
             "rel((MU0*500/0.25*3.0)**2/(2*MU0)*pi*0.010**2*0.25, 1.78e-3, 1e-2)",
             "rel((MU0*500/0.25*3.0)**2/(2*MU0), 22.6, 1e-2)"])]),

S(51, ("Mutual induction", "Hiện tượng hỗ cảm"),
  r"""Two coils near each other: a changing current in one changes the flux through the other, so an emf appears in the second coil. Figure (a): the current $i_1$ in coil 1, varied with the rheostat $R$, produces the field $\vec B_1$; part of its flux, $\Phi_{21}$ per turn, passes through coil 2, and the meter of coil 2 shows a current while $i_1$ changes. Figure (b): the roles are swapped. We write $\xi_2=-M\frac{di_1}{dt}$ and $\xi_1=-M\frac{di_2}{dt}$, where the **mutual inductance** is $M=\frac{N_2\Phi_{21}}{i_1}=\frac{N_1\Phi_{12}}{i_2}$, in henries. The same $M$ appears in both equations. $M$ depends on the sizes and numbers of turns of the two coils, on their distance and on their orientation, not on the currents. Applications: transformers, wireless phone chargers, and the induction cooker of slide 42.""",
  r"""Hai cuộn dây đặt gần nhau: dòng điện biến thiên trong cuộn này làm thay đổi từ thông qua cuộn kia, nên trong cuộn thứ hai xuất hiện suất điện động. Hình (a): dòng điện $i_1$ trong cuộn 1, thay đổi nhờ biến trở $R$, tạo ra từ trường $\vec B_1$; một phần từ thông của nó, $\Phi_{21}$ trên mỗi vòng, đi qua cuộn 2, và điện kế của cuộn 2 chỉ có dòng điện khi $i_1$ đang thay đổi. Hình (b): hai cuộn đổi vai trò. Ta viết $\xi_2=-M\frac{di_1}{dt}$ và $\xi_1=-M\frac{di_2}{dt}$, trong đó **hệ số hỗ cảm** là $M=\frac{N_2\Phi_{21}}{i_1}=\frac{N_1\Phi_{12}}{i_2}$, đơn vị henry. Cùng một $M$ xuất hiện trong cả hai phương trình. $M$ phụ thuộc kích thước và số vòng của hai cuộn, khoảng cách và hướng đặt của chúng, không phụ thuộc dòng điện. Ứng dụng: máy biến áp, sạc điện thoại không dây, và bếp từ ở slide 42.""", 3,
  why=(r"""Mutual induction is how energy is passed between circuits without contact (transformers, chargers). Exam questions ask for $M$ of two coaxial coils and the emf from $M\,di/dt$.""",
       r"""Hỗ cảm là cách truyền năng lượng giữa các mạch không cần tiếp xúc (máy biến áp, bộ sạc). Câu hỏi thi thường yêu cầu tính $M$ của hai cuộn đồng trục và suất điện động từ $M\,di/dt$."""),
  ex=[E(r"""A long solenoid (radius $3.0$ cm, $1000$ turns per metre) has a small coil of $40$ turns and radius $1.5$ cm placed coaxially at its centre. (a) Find the mutual inductance. (b) Find the emf in the small coil when the solenoid current increases at $200$ A/s. (c) If instead the current in the small coil changes at $200$ A/s, what emf appears in the solenoid? (cf. Halliday ch. 30, module 30-9)""",
        r"""Một ống dây dài (bán kính $3.0$ cm, $1000$ vòng mỗi mét) có một cuộn dây nhỏ $40$ vòng, bán kính $1.5$ cm đặt đồng trục ở giữa. (a) Tính hệ số hỗ cảm. (b) Tính suất điện động trong cuộn nhỏ khi dòng trong ống dây tăng với tốc độ $200$ A/s. (c) Nếu thay vào đó dòng trong cuộn nhỏ thay đổi với tốc độ $200$ A/s, suất điện động xuất hiện trong ống dây là bao nhiêu? (xem Halliday ch. 30, mục 30-9)""",
        (r"""(a) $M\approx3.55\times10^{-5}$ H; (b) $7.1$ mV; (c) also $7.1$ mV""", r"""(a) $M\approx3.55\times10^{-5}$ H; (b) $7.1$ mV; (c) cũng là $7.1$ mV"""),
        r"""(a) The solenoid field is $B_1=\mu_0n_1i_1$. It passes through the small coil's own area $\pi r_2^2$ (smaller than the solenoid's), so $\Phi_{21}=\mu_0n_1i_1\pi r_2^2$ and
$M=\frac{N_2\Phi_{21}}{i_1}=\mu_0n_1N_2\pi r_2^2=(4\pi\times10^{-7})(1000)(40)\pi(0.015)^2=3.55\times10^{-5}\ \text{H}$.

(b) $|\xi_2|=M\frac{di_1}{dt}=3.55\times10^{-5}\times200=7.1\times10^{-3}\ \text{V}$.

(c) The same $M$ works both ways: $|\xi_1|=M\frac{di_2}{dt}=7.1\times10^{-3}\ \text{V}$.""",
        r"""(a) Từ trường của ống dây là $B_1=\mu_0n_1i_1$. Nó đi qua diện tích của chính cuộn nhỏ $\pi r_2^2$ (nhỏ hơn diện tích ống dây), nên $\Phi_{21}=\mu_0n_1i_1\pi r_2^2$ và
$M=\frac{N_2\Phi_{21}}{i_1}=\mu_0n_1N_2\pi r_2^2=(4\pi\times10^{-7})(1000)(40)\pi(0.015)^2=3.55\times10^{-5}\ \text{H}$.

(b) $|\xi_2|=M\frac{di_1}{dt}=3.55\times10^{-5}\times200=7.1\times10^{-3}\ \text{V}$.

(c) Cùng một $M$ dùng cho cả hai chiều: $|\xi_1|=M\frac{di_2}{dt}=7.1\times10^{-3}\ \text{V}$.""",
        chk=["rel(MU0*1000*40*pi*0.015**2, 3.55e-5, 1e-2)", "rel(MU0*1000*40*pi*0.015**2*200, 7.1e-3, 1e-2)"])]),

S(52, ("Appendix: field of a long straight wire (Biot–Savart)", "Phụ lục: từ trường của dây dẫn thẳng dài (Biot–Savart)"),
  r"""Appendix: the field at distance $a$ from an infinitely long straight wire, from the Biot–Savart law. An element $I\,dx$ at position $x$ is at distance $r=\sqrt{x^2+a^2}$, and the sine of the angle between $d\vec x$ and $\vec r$ is $a/r$, so $B=\frac{\mu_0Ia}{4\pi}\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}$; by symmetry this is twice the integral from $0$ to $\infty$. The substitution $x=a\tan u$ gives $dx=a\sec^2u\,du$ and $(x^2+a^2)^{3/2}=a^3\sec^3u$, so the integrand becomes $\frac{\cos u\,du}{a^2}$ and the integral is $\frac1{a^2}[\sin u]_0^{\pi/2}=\frac1{a^2}$ (the limits are $u_1=0$, $u_2=\pi/2$; the triangle gives $\sin u=x/\sqrt{a^2+x^2}$). Result: $B=\frac{\mu_0I}{2\pi a}$.

Notes on the slide: in the long line one denominator is cut ("$a^2se$" means $a^2\sec u$), and the expression right after it drops the factor $\frac{\mu_0Ia}{2\pi}$. In the last line the middle prefactor and the result are written $\frac{\mu_0Ia}{2\pi}$, but they must be $\frac{\mu_0I}{2\pi a}$, as in the box at the top. A unit check shows it: $\frac{\mu_0Ia}{2\pi}$ is in $\text{T}\cdot\text{m}^2$, not in tesla.""",
  r"""Phụ lục: từ trường tại khoảng cách $a$ từ một dây dẫn thẳng dài vô hạn, tính bằng định luật Biot–Savart. Phần tử $I\,dx$ tại vị trí $x$ cách điểm khảo sát $r=\sqrt{x^2+a^2}$, và sin của góc giữa $d\vec x$ và $\vec r$ là $a/r$, nên $B=\frac{\mu_0Ia}{4\pi}\int_{-\infty}^{+\infty}\frac{dx}{(x^2+a^2)^{3/2}}$; do đối xứng, tích phân này bằng hai lần tích phân từ $0$ đến $\infty$. Phép đổi biến $x=a\tan u$ cho $dx=a\sec^2u\,du$ và $(x^2+a^2)^{3/2}=a^3\sec^3u$, nên biểu thức dưới dấu tích phân thành $\frac{\cos u\,du}{a^2}$ và tích phân bằng $\frac1{a^2}[\sin u]_0^{\pi/2}=\frac1{a^2}$ (cận là $u_1=0$, $u_2=\pi/2$; tam giác cho $\sin u=x/\sqrt{a^2+x^2}$). Kết quả: $B=\frac{\mu_0I}{2\pi a}$.

Lưu ý về slide: ở dòng dài, một mẫu số bị cắt ("$a^2se$" nghĩa là $a^2\sec u$), và biểu thức ngay sau nó bị mất thừa số $\frac{\mu_0Ia}{2\pi}$. Ở dòng cuối, thừa số ở biểu thức giữa và kết quả được viết là $\frac{\mu_0Ia}{2\pi}$, nhưng phải là $\frac{\mu_0I}{2\pi a}$, như trong khung ở đầu slide. Kiểm tra đơn vị thấy ngay: $\frac{\mu_0Ia}{2\pi}$ có đơn vị $\text{T}\cdot\text{m}^2$, không phải tesla.""", 2,
  ex=[E(r"""A long straight wire carries $8.0$ A. Find the magnetic field $4.0$ cm from the wire.""",
        r"""Một dây dẫn thẳng dài mang dòng $8.0$ A. Tính cảm ứng từ tại điểm cách dây $4.0$ cm.""",
        r"""$B=\dfrac{\mu_0I}{2\pi a}=4.0\times10^{-5}\ \text{T}$""",
        r"""$B=\frac{\mu_0I}{2\pi a}=\frac{(4\pi\times10^{-7})(8.0)}{2\pi(0.040)}=\frac{2\times10^{-7}\times8.0}{0.040}=4.0\times10^{-5}\ \text{T}$ (about the size of the Earth's field).""",
        r"""$B=\frac{\mu_0I}{2\pi a}=\frac{(4\pi\times10^{-7})(8.0)}{2\pi(0.040)}=\frac{2\times10^{-7}\times8.0}{0.040}=4.0\times10^{-5}\ \text{T}$ (cỡ từ trường Trái Đất).""",
        chk=["rel(MU0*8.0/(2*pi*0.040), 4.0e-5, 1e-3)",
             "rel(MU0*8*Rational(1, 25)/(2*pi)*integrate(1/(x**2 + Rational(1, 25)**2)**Rational(3, 2), (x, 0, oo)), 4.0e-5, 1e-3)"]),
      E(r"""Use the integral of slide 52 with finite limits. A straight wire segment of length $20$ cm carries $8.0$ A. Find the field at a point $4.0$ cm from the segment, on its perpendicular bisector, and compare with the infinite wire.""",
        r"""Dùng tích phân ở slide 52 với cận hữu hạn. Một đoạn dây thẳng dài $20$ cm mang dòng $8.0$ A. Tính cảm ứng từ tại điểm cách đoạn dây $4.0$ cm, nằm trên đường trung trực của nó, và so sánh với dây dài vô hạn.""",
        (r"""$B=\dfrac{\mu_0I}{2\pi a}\dfrac{\ell}{\sqrt{\ell^2+a^2}}\approx3.71\times10^{-5}\ \text{T}$ (93% of the infinite-wire value)""", r"""$B=\dfrac{\mu_0I}{2\pi a}\dfrac{\ell}{\sqrt{\ell^2+a^2}}\approx3.71\times10^{-5}\ \text{T}$ (bằng 93% giá trị của dây dài vô hạn)"""),
        r"""Half-length $\ell=0.10$ m. Same steps as the slide, with $x$ from $0$ to $\ell$:
$B=\frac{\mu_0Ia}{2\pi}\int_0^{\ell}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0Ia}{2\pi}\cdot\frac1{a^2}\left[\frac{x}{\sqrt{x^2+a^2}}\right]_0^{\ell}=\frac{\mu_0I}{2\pi a}\frac{\ell}{\sqrt{\ell^2+a^2}}$.

$\frac{\ell}{\sqrt{\ell^2+a^2}}=\frac{0.10}{\sqrt{0.10^2+0.040^2}}=0.928$, so $B=4.0\times10^{-5}\times0.928=3.71\times10^{-5}\ \text{T}$.

For $\ell\to\infty$ the factor tends to 1 and we recover $\mu_0I/2\pi a$.""",
        r"""Nửa chiều dài $\ell=0.10$ m. Các bước như trên slide, với $x$ từ $0$ đến $\ell$:
$B=\frac{\mu_0Ia}{2\pi}\int_0^{\ell}\frac{dx}{(x^2+a^2)^{3/2}}=\frac{\mu_0Ia}{2\pi}\cdot\frac1{a^2}\left[\frac{x}{\sqrt{x^2+a^2}}\right]_0^{\ell}=\frac{\mu_0I}{2\pi a}\frac{\ell}{\sqrt{\ell^2+a^2}}$.

$\frac{\ell}{\sqrt{\ell^2+a^2}}=\frac{0.10}{\sqrt{0.10^2+0.040^2}}=0.928$, nên $B=4.0\times10^{-5}\times0.928=3.71\times10^{-5}\ \text{T}$.

Khi $\ell\to\infty$ thừa số này tiến tới 1 và ta lại được $\mu_0I/2\pi a$.""",
        chk=["rel(MU0*8.0/(2*pi*0.040)*0.10/sqrt(0.10**2 + 0.040**2), 3.71e-5, 1e-2)",
             "rel(MU0*8*Rational(1, 25)/(2*pi)*integrate(1/(x**2 + Rational(1, 25)**2)**Rational(3, 2), (x, 0, Rational(1, 10))), 3.71e-5, 1e-2)",
             "rel(0.10/sqrt(0.10**2 + 0.040**2), 0.928, 1e-3)"])]),
]
