# Rule: System Overview

- Product name: **BeyondAI-Scientist**. System Architecture và AI Research là **transition**: Data, Question & Hypothesis, Experiment Design đối chiếu code; Execution dùng target-state của brief Report 7. Deployment là **current-state của Compose production**, không phải xác nhận server đang chạy.
- System Architecture (Figure 15) và Workspace Architecture (Figure 16) vẽ theo tầng bằng ký hiệu UML 2, dùng chung [uml_layers.py](uml_layers.py): mỗi tầng là package «layer», mỗi khối là «component» vuông nét đen kèm icon có màu thương hiệu (icon chung tô một màu xanh), connector đầu mở ghi giao thức và sync/async, khung nét đứt «system» hoặc «subsystem». Không bo góc, không dải màu, không ô số tầng, không câu mô tả dài. Deployment giữ style UML phẳng trắng/đen. AI Research và Harness Core không còn dùng trong Report 7 (đã gộp thành Workspace Architecture). Không thêm note lên canvas.
- Nội dung kiến trúc theo Project, Workspace, Run, Links, Study Record, agent per Workspace, Skill Registry và sandbox kernel. Bảy luật toàn vẹn là enforcement trong code; Skill không thay enforcement. Không đồng nhất Workspace với một container engine.
- Deployment: service, image, network và volume phải có nguồn từ Compose. Ingress ngoài Compose phải phân biệt với container do Compose khai báo; mọi communication path ghi giao thức. Không thêm service target khi production chưa khai báo.
- Deployment dùng `«device»`, `«executionEnvironment»`, `«artifact»` trong hình chữ nhật phẳng, không dùng khối 3D.
- System Architecture: nhãn connector là tên interface và giao thức, đặt tay cạnh đường, không che khung; đường vuông góc, không xuyên qua component.
- Vai người dùng: Researcher, Project Manager, Reviewer, Tenant Admin, Platform Operator.
- Chỉ sửa file trong folder được giao; giữ file editable và source. Không đổi tên hoặc số page/tab; không sửa các bản v2/v3/Harness không nằm trong mapping report được README xác nhận.
- Rerun builder của hình bị sửa; chạy `xmllint --noout` trên mọi `.drawio` đã đổi và kiểm tra HTML/SVG phù hợp. Brief 2026-12-12 giao controller export PNG bằng draw.io: lượt này **không export PNG**. Ghi rõ nếu chưa kiểm render cuối; không báo XML check là render check.
- Nguồn, mapping report và các mismatch target/code được ghi ở [README.md](README.md). Không commit trong nhiệm vụ này.
