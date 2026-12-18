# Rule: Use Case Diagram

Chuẩn: UML 2.5.1 (OMG), mục 18 Use Cases. Vị trí trong report: Figure 10, III 2.2.1. View hiện hành là **target-state LOGOS Workspaces**, theo [UC map của Report 7](../../deliverables/report7-logos-uc-map.md), cột “New heading”. Áp dụng thêm [quy tắc chung](../README.md#common-rules-bắt-buộc-cho-mọi-diagram); brief Figure 10 giữ style cũ và giao export PNG cho controller.

## Mục đích
Thể hiện actor nào dùng chức năng (use case) nào của hệ thống, và quan hệ giữa các use case. Không thể hiện thứ tự hay luồng xử lý.

## Ký hiệu bắt buộc
| Element | Ký hiệu draw.io | Quy tắc |
|---|---|---|
| Actor người | `UML > Actor` (stick figure) | Giữ năm actor hiện có: User, Researcher, Project Manager, Reviewer, Platform Admin. |
| Actor hệ thống ngoài | Hình chữ nhật, stereotype `«actor»`, chữ đậm | Giữ AI Provider, Literature & Evidence Sources, External Data Sources ở bên phải system boundary. Không thêm actor ngoài inventory gốc. |
| System boundary | Hình chữ nhật, tên `BeyondAI-Scientist` ở trên | Mọi use case nằm trong; mọi actor nằm ngoài. |
| Use case | Ellipse | Tên **bắt đầu bằng động từ mạnh** + danh từ, dùng thuật ngữ nghiệp vụ: `Start a Workspace Run`. Không hiển thị mã UC trong ellipse; giữ mã trong metadata `data-uc-id` để truy vết danh mục. |
| Association | Đường liền thẳng, không mũi tên | Chỉ nối actor tới hub “Manage …” của nhóm; không nối trực tiếp UC con. Không có `edgeStyle` hoặc waypoint. Quyền chi tiết của mỗi UC giữ trong metadata. |
| Include | Mũi tên nét đứt, đầu mở, nhãn `«include»`, **từ use case gốc chỉ tới use case được include** | Chỉ dùng khi use case gốc **luôn** gọi use case kia. Use case được include đặt bên phải use case gốc. |
| Extend | Mũi tên nét đứt thẳng, đầu mở, nhãn `«extend»`, **từ use case mở rộng chỉ về use case gốc** | Các UC con nằm quanh hub “Manage …” theo vòng; đường ngắn, không có `edgeStyle` hoặc waypoint. Nhãn gắn vào đường, đặt sát đường và có khoảng hở. |
| Generalization | Đường liền, đầu tam giác rỗng chỉ về phía tổng quát | Chỉ giữa actor: Project Manager kế thừa Researcher; Researcher, Reviewer, Platform Admin kế thừa User. Không dùng giữa use case. |

## Bố cục
- Giữ cấu trúc sơ đồ cũ của người dùng trên đúng một trang trong một file `.drawio`. Không tách thành overview, module hoặc trang chi tiết theo nhóm FE. Khi cập nhật nghiệp vụ, sửa trực tiếp các actor, use case và quan hệ cần thiết trong bố cục hiện có; chỉ điều chỉnh vị trí cục bộ khi cần tránh chồng lấn.
- Phong cách theo ảnh tham chiếu của người dùng: một khung hệ thống lớn theo chiều dọc; Project Manager và Researcher ở bên trái, actor hỗ trợ và quản trị ở bên phải; các ellipse tạo thành cụm chức năng chính–phụ, rải quanh use case trung tâm của từng cụm. Giữ nền trắng, nét mảnh, chữ đen và bố cục tổng thể hiện có; không chuyển sang danh sách ellipse xếp đều thành một cột.
- Đường association từ actor tỏa tới use case liên quan, dừng ở biên ellipse; bố trí include/extend gần cụm tương ứng để tránh đi xuyên hình. Hình tham chiếu định hướng bố cục, không thay thế quy tắc ngữ nghĩa UML hoặc tên/quyền trong BRD, PRD và Report III.
- Actor chính và use case chính ở góc trên trái. Actor phụ và hệ thống ngoài bên phải.
- User ở trên trái, Project Manager ở giữa trái, Researcher ở dưới trái; Platform Admin ở trên phải, Reviewer ở dưới phải. Ba actor ngoài hệ thống ở mép phải gần cụm tương ứng. Không nhân bản actor.
- Riêng Figure 10, association và extend dùng đường thẳng theo file tham chiếu cũ, thay cho quy tắc đường vuông góc chung. Chỉ generalization giữa actor được chạy dọc mép ngoài phía trên/trái/phải như bản cũ. Không đường nào đi xuyên ellipse.
- Use case thường xảy ra trước đặt cao hơn.
- Actor không nối trực tiếp với actor (ngoại trừ generalization).
- Use case cùng FE đặt gần nhau thành cụm trong cùng khung hệ thống; không thêm package/module box chia vùng.
- Khi có nhiều use case, mở rộng vùng vẽ và điều chỉnh khoảng cách trong cùng trang; không tự tách diagram theo nhóm FE hoặc tạo overview.

## Không được
- Vẽ luồng, thứ tự bước, hoặc nối use case với use case bằng đường liền.
- Dùng `«include»`/`«extend»` chỉ để biểu diễn thứ tự bước. Có thể tách hành vi bắt buộc dùng chung thành included use case khi có yêu cầu và luồng rõ ràng; included use case không bắt buộc có actor khởi động riêng.
- Đặt màn hình, bảng dữ liệu hay tên API vào use case.

## Checklist
- [ ] Đủ đúng 57 UC-01 … UC-57, tên theo “New heading” trong UC map, một ellipse cho mỗi mã; giữ mã trong `data-uc-id`.
- [ ] Đúng chín cụm theo heading 4.2.1 … 4.2.9; các ellipse trung tâm “Manage …” là nhóm bổ trợ, không gán mã UC.
- [ ] Giữ đúng năm actor người và ba actor ngoài hệ thống của file gốc. Local Node không có trong file gốc Figure 10 nên không tự thêm.
- [ ] Mỗi UC có actor chịu trách nhiệm trong `data-primary-actor`, truy vết qua association tới cụm và generalization actor. Association tới cụm thể hiện phạm vi chức năng, không cấp mọi quyền trong cụm; điều kiện owner, PM và requester giữ trong metadata.
- [ ] Mỗi UC con dùng đường nét đứt, đầu mở, nhãn `«extend»` trỏ về đúng ellipse “Manage …” của nhóm; không dùng include để diễn tả thứ tự các Workspace.
- [ ] UC-38 … UC-41 ghi rõ target behaviour của Execution trong tooltip/metadata; UC-43 ghi requester accept/decline theo code, thay quy tắc Link của brief; Release giữ giới hạn hiện thực liên quan run packages.
- [ ] XML hợp lệ, không trùng mã hoặc dangling endpoint; không chồng node/label; không có đường xuyên ellipse. Association/extend thẳng, không waypoint; nhãn có khoảng hở. Không thêm ghi chú lên canvas.

## Nguồn
- OMG UML 2.5.1, §18 UseCases.
- Ambler, [UML 2 Use Case Diagramming Guidelines](https://agilemodeling.com/style/useCaseDiagram.htm).
- [uml-diagrams.org: Use Case Diagrams](https://www.uml-diagrams.org/use-case-diagrams.html).


## Hiệu chỉnh Figure 10 ngày 2026-12-12

- Giữ một file, một tab `Use Case Diagram`, khung dọc BeyondAI-Scientist, nền trắng, ellipse, actor và font của bản cũ. Sửa trực tiếp XML vì folder không có Python builder.
- Cụm chức năng theo UC map, thay các cụm và UC của hệ thống cũ ngay trong file hiện hành. Không giữ các ellipse phụ thuộc danh mục cũ ngoài 57 UC và chín hub.
- AI Provider đã có trong file; thêm tên Model Provider sau khi kiểm tra `logos_agent/config.py`, không tạo actor mới. Các vai Assistant, Methodologist, Skeptic và Critic là nội bộ.
- Tên UC giữ đúng UC map; tên nhóm đầy đủ nằm trong `data-group-name`. Không hiển thị mã UC hoặc trạng thái implementation trên canvas.
- Nguồn, giới hạn code và kết quả validation ghi trong [README](README.md). PNG do controller export bằng draw.io sau bước này; không dùng ảnh cũ để xác nhận bản mới.
