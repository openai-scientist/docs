# Class Diagrams — Mermaid

Xuất từ [class_model.py](class_model.py) bằng [build_class_diagrams.py](build_class_diagrams.py), cùng nội dung với file draw.io; mỗi khối đặt nền trắng, chữ và nét đen. Class chỉ có tên (không ngăn thành viên) thuộc nhóm khác và được vẽ lại để thể hiện phụ thuộc. Chạy lại builder sẽ ghi đè các chỉnh tay trong file này.

## 1. Authentication & Account

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class AuthenticationController {
        <<controller>>
        +request#95;email#95;code(email : String) void
        +sign#95;in#95;with#95;code(input : EmailCode) Session
        +sign#95;in#95;with#95;google(code : String) Session
        +current#95;session(token : String) User
        +complete#95;onboarding(input : ProfileInput) User
        +update#95;profile(input : ProfileInput) User
        +sign#95;out(session#95;id : UUID) void
    }
    class AuthenticationService {
        <<service>>
        +request#95;code(email : String) void
        +verify#95;code(input : EmailCode) Session
        +sign#95;in#95;google(code : String) Session
        +validate#95;session(token : String) User
        +revoke#95;session(session#95;id : UUID) void
        -resolve#95;user(email : String) User
    }
    class AccountService {
        <<service>>
        +complete#95;onboarding(input : ProfileInput) User
        +update#95;profile(input : ProfileInput) User
    }
    class AuthorizationService {
        <<service>>
        +require#95;role(user : User, project#95;id : UUID, action : Action) void
        +can#95;read#95;metadata(user : User) Boolean
    }
    class GoogleIdentityProvider {
        <<external>>
        +authorize(client#95;id : String, scope : String) AuthorizationCode
        +verify#95;identity(code : String) Identity
    }
    class EmailDelivery {
        <<external>>
        +send#95;code(email : String, code : String) void
    }
    class User {
        <<entity>>
        - id : UUID
        - status : String
        - email : String
        - display#95;name : String [0..1]
    }
    class Session {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - status : String
        - expires#95;at : DateTime
    }
    class IdentityLink {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - status : String
        - provider : String
    }
    class Membership {
        <<entity>>
        - id : UUID
        - tenant#95;id : UUID
        - user#95;id : UUID
        - project#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
    }
    class RoleGrant {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - membership#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
        - role : ProjectRole
    }
    class ProjectRole {
        <<enumeration>>
        project#95;manager
        researcher
        reviewer
    }
    AuthenticationController ..> AuthenticationService : signs in / out
    AuthenticationController ..> AccountService : updates profile
    AuthenticationController ..> AuthorizationService : checks access
    AuthenticationService ..> GoogleIdentityProvider : verifies identity
    AuthenticationService ..> EmailDelivery : sends code
    AuthenticationService ..> Session : manages sessions
    AuthenticationService ..> User : resolves verified email
    AuthenticationService ..> IdentityLink : links Google identity
    AccountService ..> User : updates
    AuthorizationService ..> Membership : reads memberships
    AuthorizationService ..> RoleGrant : checks project role
    User "1" *-- "0..*" Session : sessions
    User "1" *-- "0..*" IdentityLink : identity links
    User "1" -- "0..*" Membership : memberships
    Membership "1" -- "0..*" RoleGrant : role grants
    RoleGrant ..> ProjectRole : uses type
```

## 2. Project Workspace

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class ProjectController {
        <<controller>>
        +create(input : ProjectInput) Project
        +list#95;projects() Project [0..∗]
        +get#95;overview(project#95;id : UUID) ProjectOverview
        +update(project#95;id : UUID, input : ProjectInput) void
        +archive(project#95;id : UUID) void
        +complete(project#95;id : UUID) void
        +delete#95;project(project#95;id : UUID, confirmation : String) void
        +transfer#95;ownership(project#95;id : UUID, user#95;id : UUID) void
        +invite#95;member(project#95;id : UUID, email : String, role : ProjectRole) Invitation
        +change#95;role(member#95;id : UUID, role : ProjectRole) void
        +remove#95;member(member#95;id : UUID) void
        +accept#95;invitation(invitation#95;id : UUID) Membership
        +decline#95;invitation(invitation#95;id : UUID) void
        +resend#95;invitation(invitation#95;id : UUID) void
        +cancel#95;invitation(invitation#95;id : UUID) void
        +upload#95;document(project#95;id : UUID, input : DocumentInput) Document
        +list#95;documents(project#95;id : UUID) Document [0..∗]
        +download#95;document(document#95;id : UUID) File
        +delete#95;document(document#95;id : UUID) void
        +set#95;notification#95;preferences(project#95;id : UUID, input : PreferencesInput) void
        +list#95;activity(project#95;id : UUID, filter : ActivityFilter) AuditEvent [0..∗]
    }
    class ProjectService {
        <<service>>
        +create(input : ProjectInput) Project
        +list#95;for#95;user(user#95;id : UUID) Project [0..∗]
        +get#95;overview(project#95;id : UUID) ProjectOverview
        +update(project#95;id : UUID, input : ProjectInput) void
        +archive(project#95;id : UUID) void
        +complete(project#95;id : UUID) void
        +delete(project#95;id : UUID) void
        +list#95;activity(project#95;id : UUID, filter : ActivityFilter) AuditEvent [0..∗]
        -record#95;change(action : String) void
    }
    class MembershipService {
        <<service>>
        +change#95;role(member#95;id : UUID, role : ProjectRole) void
        +remove(member#95;id : UUID) void
        +transfer#95;ownership(project#95;id : UUID, user#95;id : UUID) void
        -require#95;active#95;manager(project#95;id : UUID) void
    }
    class InvitationService {
        <<service>>
        +invite(project#95;id : UUID, email : String, role : ProjectRole) Invitation
        +accept(invitation#95;id : UUID) Membership
        +decline(invitation#95;id : UUID) void
        +resend(invitation#95;id : UUID) void
        +cancel(invitation#95;id : UUID) void
        -reject#95;expired(invitation : Invitation) void
    }
    class DocumentService {
        <<service>>
        +add(project#95;id : UUID, input : DocumentInput) Document
        +list(project#95;id : UUID) Document [0..∗]
        +download(document#95;id : UUID) File
        +delete(document#95;id : UUID) void
    }
    class AuthorizationService {
        <<service>>
    }
    class AuthenticationService {
        <<service>>
    }
    class NotificationPreferenceService {
        <<service>>
    }
    class Project {
        <<entity>>
        - id : UUID
        - tenant#95;id : UUID
        - project#95;template#95;id : UUID
        - name : String
        - status : ProjectStatus
    }
    class ProjectStatus {
        <<enumeration>>
        active
        completed
        archived
    }
    class User {
        <<entity>>
        - id : UUID
        - status : String
        - email : String
    }
    class Membership {
        <<entity>>
        - id : UUID
        - tenant#95;id : UUID
        - user#95;id : UUID
        - project#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
    }
    class Invitation {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - status : String
        - email : String
        - expires#95;at : DateTime
    }
    class BudgetAccount {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - status : String
        - monthly#95;limit : Decimal
    }
    class NotificationPreference {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - status : String
    }
    class ActivityProjection {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - last#95;event#95;position : Integer
    }
    class AuditEvent {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - audit#95;checkpoint#95;id : UUID
        - action : String
        - time : DateTime
    }
    ProjectController ..> ProjectService : manages projects
    ProjectController ..> MembershipService : manages members
    ProjectController ..> InvitationService : manages invitations
    ProjectController ..> DocumentService : manages documents
    ProjectController ..> AuthorizationService : checks access
    ProjectController ..> AuthenticationService : validates session
    ProjectController ..> NotificationPreferenceService : sets preferences
    ProjectService ..> Project : manages
    ProjectService ..> AuditEvent : records changes
    ProjectService ..> ActivityProjection : lists activity
    MembershipService ..> Membership : maintains
    InvitationService ..> Invitation : issues / resolves
    NotificationPreferenceService ..> NotificationPreference : updates
    Project ..> ProjectStatus : uses type
    Project "1" -- "0..*" Membership : memberships
    Membership "0..*" -- "1" User : member
    Project "1" *-- "0..*" Invitation : invitations
    Project "1" -- "1" BudgetAccount : budget
```

## 3. Data Management

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class DataController {
        <<controller>>
        +upload(input : UploadInput) DataFileVersion
        +get#95;dataset(dataset#95;id : UUID) DatasetDetail
        +rename#95;dataset(dataset#95;id : UUID, name : String) void
        +delete#95;dataset(dataset#95;id : UUID) void
        +upload#95;version(dataset#95;id : UUID, input : UploadInput) DataFileVersion
        +preview(version#95;id : UUID) TablePreview
        +download(version#95;id : UUID) File
        +import#95;data(connection#95;id : UUID) DataFileVersion
        +browse#95;connection(connection#95;id : UUID, schema : String) TableRef [0..∗]
        +preview#95;source(connection#95;id : UUID, source : AnySource) TablePreview
        +rename#95;connection(connection#95;id : UUID, name : String) void
        +test#95;connection(connection#95;id : UUID) CheckResult
        +delete#95;connection(connection#95;id : UUID) void
        +connect#95;google(project#95;id : UUID) Connector
        +request#95;pairing#95;code(project#95;id : UUID) PairingCode
        +pair#95;node(code : String) Connector
        +propose#95;datasets(node#95;id : UUID, manifests : Manifest [1..∗]) void
        +revoke#95;node(node#95;id : UUID) void
        +push#95;update(event : DomainEvent) void
    }
    class DataService {
        <<service>>
        +create#95;dataset(input : DatasetInput) DataSource
        +get#95;detail(dataset#95;id : UUID) DatasetDetail
        +rename(dataset#95;id : UUID, name : String) void
        +delete(dataset#95;id : UUID) void
        +add#95;version(dataset#95;id : UUID, input : UploadInput) DataFileVersion
        +preview(version#95;id : UUID) TablePreview
        +download(version#95;id : UUID) File
        +import#95;data(connection : Connector) DataFileVersion
        +browse(connection#95;id : UUID, schema : String) TableRef [0..∗]
        +preview#95;source(connection#95;id : UUID, source : AnySource) TablePreview
        +rename#95;connection(connection#95;id : UUID, name : String) void
        +test#95;connection(connection#95;id : UUID) CheckResult
        +delete#95;connection(connection#95;id : UUID) void
        +authorize#95;google(project#95;id : UUID) Connector
        -block#95;internal#95;hosts(uri : String) void
    }
    class DatasetVersionService {
        <<service>>
        +create(dataset#95;id : UUID, source : String) DataFileVersion
        +verify#95;hash(version : DataFileVersion) Boolean
        -prevent#95;overwrite(version#95;id : UUID) void
    }
    class AuthorizationService {
        <<service>>
    }
    class SecretService {
        <<service>>
    }
    class GoogleIdentityProvider {
        <<external>>
    }
    class ConnectorFactory {
        <<interface>>
        +#95;#95;call#95;#95;(kind : String, config : Map, secret : Map) SourceConnector
    }
    class SourceConnector {
        <<interface>>
        +test() void
        +list#95;tables(schema : String, search : String [0..1], limit : Integer) TableRef [0..∗]
        +list#95;columns(schema : String, table : String) Column [0..∗]
        +open#95;rows(source : AnySource, max#95;rows : Integer [0..1]) AsyncContext~RowStream~
    }
    class GoogleSheetsConnector {
        <<service>>
        +test() void
        +list#95;tables(schema : String, search : String [0..1], limit : Integer) TableRef [0..∗]
        +list#95;columns(schema : String, table : String) Column [0..∗]
        +open#95;rows(source : AnySource, max#95;rows : Integer [0..1]) AsyncContext~RowStream~
    }
    class DataSource {
        <<entity>>
        - id : UUID
        - connector#95;id : UUID
        - status : String
        - name : String
    }
    class DataVersionRef {
        <<entity>>
        - id : UUID
        - data#95;source#95;id : UUID
        - core#95;id : UUID
        - core#95;version : Integer
        - digest : String
    }
    class DataFileVersion {
        <<entity>>
        - id : UUID
        - data#95;version#95;ref#95;id : UUID
        - status : String
    }
    class Connector {
        <<entity>>
        - id : UUID
        - service#95;principal#95;id : UUID
        - status : String
    }
    class DataUseGrant {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - data#95;source#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
    }
    class AuditEvent {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - audit#95;checkpoint#95;id : UUID
        - action : String
        - time : DateTime
    }
    DataController ..> DataService : manages datasets
    DataController ..> AuthorizationService : checks access
    DataService ..> DatasetVersionService : creates versions
    DataService ..> SecretService : seals credentials
    DataService ..> ConnectorFactory : uses factory
    DataService ..> GoogleIdentityProvider : authorizes Google source
    ConnectorFactory ..> SourceConnector : creates connector
    GoogleSheetsConnector ..|> SourceConnector : implements
    DataService ..> DataSource : manages
    DataService ..> Connector : imports through
    DataService ..> DataUseGrant : checks data use
    DatasetVersionService ..> DataFileVersion : creates / verifies
    DatasetVersionService ..> DataVersionRef : references version
    DataSource "1" *-- "0..*" DataVersionRef : versions
    DataVersionRef "1" -- "0..1" DataFileVersion : stored file
    Connector "1" -- "0..*" DataSource : sources
    DataSource "1" -- "0..*" DataUseGrant : use grants
```

## 4. Research Run

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class PlatformAPI {
        <<service>>
        +start#95;research#95;run(case#95;id : UUID, dataset#95;version#95;id : UUID) ResearchRun
        +get#95;run(run#95;id : UUID) ResearchRun
        +answer#95;stage#95;gate(stage#95;run#95;id : UUID, answer : Answer) void
        +rerun#95;stage(stage#95;run#95;id : UUID) StageRun
        +raise#95;run#95;budget(run#95;id : UUID, amount : Integer) void
        +stop#95;research#95;run(run#95;id : UUID) void
        -admit(run#95;id : UUID) void
        -start#95;stage(run#95;id : UUID, stage#95;key : String) StageRun
        -apply#95;engine#95;event(event : RunEvent) void
        -consult#95;aIPI(stage#95;run#95;id : UUID, kind : String) AIPIConsultation
        +create#95;release#95;manifest(run#95;id : UUID) ReleaseManifest
    }
    class StageService {
        <<external>>
        +start#95;run(command : EngineCommand) String
        +cancel#95;run(engine#95;run#95;id : String) void
        +events(engine#95;run#95;id : String, after#95;seq : Integer) RunEvent [0..∗]
    }
    class DatasetVersion {
        <<entity>>
        - id : UUID
        - dataset#95;id : UUID
        - version#95;number : Integer
        - sha256 : String
        - row#95;count : Integer
    }
    class ResearchRun {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - research#95;case#95;id : UUID
        - dataset#95;version#95;id : UUID [0..1]
        - pipeline#95;key : String
        - current#95;stage#95;key : String [0..1]
        - status : String
        - token#95;budget : Integer
        - tokens#95;used : Integer
        - started#95;at : DateTime [0..1]
        - finished#95;at : DateTime [0..1]
    }
    class StageRun {
        <<entity>>
        - id : UUID
        - research#95;run#95;id : UUID
        - stage#95;key : String
        - engine#95;key : String
        - engine#95;run#95;id : String [0..1]
        - iteration : Integer
        - status : String
        - tokens#95;used : Integer
        - finished#95;at : DateTime [0..1]
    }
    class EngineCommand {
        <<entity>>
        - id : String
        - kind : String
        - engine#95;key : String
        - stage#95;run#95;id : UUID [0..1]
        - state : String
        - attempts : Integer
        - settled#95;at : DateTime [0..1]
    }
    class RunEvent {
        <<entity>>
        - run#95;id : UUID
        - seq : Integer
        - stage#95;run#95;id : UUID [0..1]
        - type : String
        - summary : String [0..1]
        - created#95;at : DateTime
    }
    class AIPIConsultation {
        <<entity>>
        - id : UUID
        - research#95;run#95;id : UUID
        - stage#95;run#95;id : UUID [0..1]
        - kind : String
        - status : String
        - tokens#95;used : Integer
    }
    class ResearchCase {
        <<entity>>
        - id : UUID
        - project#95;id : UUID
        - version#95;number : Integer
        - body : String
        - created#95;at : DateTime
    }
    class ReleaseManifest {
        <<entity>>
        - id : UUID
        - run#95;id : UUID
        - package#95;hash : String
        - purpose : String
        - approval#95;request#95;id : UUID
    }
    class NotificationEmail {
        <<entity>>
        - id : UUID
        - recipient#95;user#95;id : UUID
        - status : String
        - attempts : Integer
    }
    PlatformAPI ..> StageService : sends commands
    PlatformAPI ..> EngineCommand : records
    PlatformAPI ..> NotificationEmail : queues
    ResearchRun "0..*" -- "1" ResearchCase : investigates
    ResearchRun "0..*" -- "0..1" DatasetVersion : uses
    ResearchRun "1" *-- "0..*" StageRun : stages
    ResearchRun "1" *-- "0..*" RunEvent : timeline
    ResearchRun "1" -- "0..*" AIPIConsultation : advice
    ResearchRun "1" -- "0..*" ReleaseManifest : releases
    StageRun "0..1" -- "0..*" EngineCommand : commands
```

## 5. Research Engines

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class PlatformAPI {
        <<service>>
    }
    class StageService {
        <<service>>
        +start#95;run(command : EngineCommand) String
        +cancel#95;run(engine#95;run#95;id : String) void
        -run#95;step(step : Step) void
        -evaluate#95;contract(items : ContractItem [1..∗]) ContractOutcome
        -publish(artifact : HandoffArtifact) void
    }
    class EngineSpec {
        <<entity>>
        - engine#95;key : String
        - version : String
        - steps : Step [1..∗]
        - primary#95;artifact : String
        - gates : GateSpec [0..∗]
        - input#95;schemas : String [0..∗]
    }
    class ContractItem {
        <<entity>>
        - key : String
        - covers : String
        - requires : String [0..∗]
        - label : String
        +check(workspace : Workspace) CheckResult
    }
    class DatasetStage {
        <<service>>
        +run(input : DatasetVersion) DatasetSnapshot
    }
    class HypothesisStage {
        <<service>>
        +run(input : DatasetSnapshot) HypothesisSet
    }
    class ExperimentDesignStage {
        <<service>>
        +run(input : HypothesisSet) AnalysisPlan
    }
    class ExecutionStage {
        <<service>>
        +run(input : AnalysisPlan) EvidenceBundle
    }
    class WritingStage {
        <<service>>
        +run(input : EvidenceBundle) ManuscriptPackage
    }
    class HandoffArtifact {
        <<entity>>
        - schema#95;id : String
        - version : Integer
        - sha256 : String
        - filename : String
    }
    class DatasetSnapshot {
        <<entity>>
    }
    class HypothesisSet {
        <<entity>>
    }
    class AnalysisPlan {
        <<entity>>
    }
    class EvidenceBundle {
        <<entity>>
    }
    class ManuscriptPackage {
        <<entity>>
    }
    PlatformAPI ..> StageService : sends commands
    StageService ..> EngineSpec : runs
    EngineSpec "1" *-- "1..*" ContractItem : contract
    DatasetStage --|> StageService
    HypothesisStage --|> StageService
    ExperimentDesignStage --|> StageService
    ExecutionStage --|> StageService
    WritingStage --|> StageService
    StageService ..> HandoffArtifact : publishes
    DatasetSnapshot --|> HandoffArtifact
    HypothesisSet --|> HandoffArtifact
    AnalysisPlan --|> HandoffArtifact
    EvidenceBundle --|> HandoffArtifact
    ManuscriptPackage --|> HandoffArtifact
```

## 6. AI Principal Investigator

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class DecisionController {
        <<controller>>
        +answer(item#95;id : UUID, option : String) void
        +submit#95;charter(run#95;id : UUID, input : CharterInput) RunTimelineEntry
        +endorse#95;advice(consultation#95;id : UUID) void
        +retry#95;consultation(consultation#95;id : UUID) void
        +get#95;lab#95;notebook(run#95;id : UUID) RunTimelineEntry [0..∗]
        +get#95;pi#95;overview(run#95;id : UUID) PiOverview
        +triage(item#95;id : UUID, decision : String) void
        +push#95;update(event : DomainEvent) void
    }
    class DecisionService {
        <<service>>
        +create#95;request(input : DecisionInput) DecisionTask
        +answer(item#95;id : UUID, option : String) void
        +list#95;actionable(user#95;id : UUID) DecisionTask [0..∗]
        +submit#95;charter(run#95;id : UUID, input : CharterInput) RunTimelineEntry
        +request#95;consultation(run#95;id : UUID, trigger : String) RunTimelineEntry
        +endorse#95;advice(consultation#95;id : UUID) void
        +retry#95;consultation(consultation#95;id : UUID) RunTimelineEntry
        +get#95;lab#95;notebook(run#95;id : UUID) RunTimelineEntry [0..∗]
        +get#95;pi#95;overview(run#95;id : UUID) PiOverview
        +expire#95;pinned#95;item(item#95;id : UUID) void
        -close#95;unanswered#95;and#95;end#95;with#95;gaps(item#95;id : UUID) void
    }
    class AIPrincipalInvestigator {
        <<service>>
        +consult(context : RunContext) Advice
        +propose#95;next#95;step(run#95;id : UUID) String
        -reject#95;pinned#95;decision(item : DecisionTask) void
    }
    class AuthorizationService {
        <<service>>
    }
    class RunOrchestrator {
        <<service>>
    }
    class ExecutionEngine {
        <<service>>
    }
    class RunRequest {
        <<entity>>
        - id : UUID
        - inquiry#95;ref#95;id : UUID
        - state : RunState
    }
    class RunTimelineEntry {
        <<entity>>
        - id : UUID
        - run#95;request#95;id : UUID
        - run#95;plan#95;step#95;id : UUID
    }
    class EffectiveConfigSnapshot {
        <<entity>>
        - id : UUID
        - config#95;version#95;id : UUID
    }
    class ScientificObjectRef {
        <<entity>>
        - id : UUID
        - inquiry#95;ref#95;id : UUID
        - core#95;plan#95;id : UUID
        - core#95;id : UUID
        - core#95;version : Integer
        - digest : String
    }
    class DecisionTask {
        <<entity>>
        - id : UUID
        - scientific#95;object#95;ref#95;id : UUID
        - status : String
    }
    class DecisionResponse {
        <<entity>>
        - id : UUID
        - decision#95;task#95;id : UUID
        - status : String
    }
    class AuditEvent {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - audit#95;checkpoint#95;id : UUID
        - action : String
        - time : DateTime
    }
    DecisionController ..> DecisionService : answers / consults
    DecisionController ..> AuthorizationService : checks access
    DecisionController ..> ExecutionEngine : triages candidates
    DecisionService ..> AIPrincipalInvestigator : consults
    DecisionService ..> RunOrchestrator : resumes / marks stale
    DecisionService ..> DecisionTask : creates / resolves
    DecisionService ..> DecisionResponse : records
    DecisionService ..> AuditEvent : logs decision
    DecisionService ..> RunTimelineEntry : records charter
    AIPrincipalInvestigator ..> RunTimelineEntry : writes advice
    AIPrincipalInvestigator ..> EffectiveConfigSnapshot : reads at run start
    AIPrincipalInvestigator ..> ScientificObjectRef : reads outcome
    RunRequest "1" *-- "0..*" RunTimelineEntry : timeline
    RunRequest "1" -- "1" EffectiveConfigSnapshot : config
    DecisionTask "1" -- "0..*" DecisionResponse : responses
```

## 7. Notifications & Integrations

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class CollaborationController {
        <<controller>>
        +list#95;notifications() Notification [0..∗]
        +mark#95;read(notification#95;id : UUID) void
        +mark#95;all#95;read() void
        +set#95;preferences(input : PreferencesInput) void
        +list#95;inbox() DecisionTask [0..∗]
        +list#95;review#95;queue() ReviewItem [0..∗]
        +push#95;update(event : DomainEvent) void
    }
    class NotificationService {
        <<service>>
        +create(event : ProjectEvent) Notification
        +list#95;for#95;user(user#95;id : UUID) Notification [0..∗]
        +mark#95;read(notification#95;id : UUID) void
        +mark#95;all#95;read(user#95;id : UUID) void
        +retry#95;email(email#95;id : UUID) void
        -allow#95;external#95;notice(item : DecisionTask) Boolean
        -select#95;authorized#95;recipients(item : DecisionTask) UUID [0..∗]
    }
    class NotificationPreferenceService {
        <<service>>
        +update(input : PreferencesInput) NotificationPreference
        +resolve#95;for#95;project(project#95;id : UUID) NotificationPreference
    }
    class CommentService {
        <<service>>
        +add(input : CommentInput) Discussion
        +list(object#95;ref : ObjectRef) Discussion [0..∗]
        +edit(comment#95;id : UUID, text : String) void
        +delete(comment#95;id : UUID) void
        -require#95;project#95;role(actor#95;id : UUID) void
    }
    class ReviewService {
        <<service>>
        +list#95;queue(user#95;id : UUID) ReviewItem [0..∗]
    }
    class AuthorizationService {
        <<service>>
    }
    class AuthenticationService {
        <<service>>
    }
    class DecisionService {
        <<service>>
    }
    class Notification {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - last#95;event#95;position : Integer
        - kind : String
        - read#95;at : DateTime [0..1]
    }
    class DeliveryAttempt {
        <<entity>>
        - id : UUID
        - notification#95;id : UUID
        - channel : String
    }
    class NotificationPreference {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - status : String
    }
    class Discussion {
        <<entity>>
        - id : UUID
        - scientific#95;object#95;ref#95;id : UUID
        - status : String
        - text : String
    }
    class ReviewComment {
        <<entity>>
        - id : UUID
        - review#95;assignment#95;id : UUID
        - status : String
    }
    class Membership {
        <<entity>>
        - id : UUID
        - tenant#95;id : UUID
        - user#95;id : UUID
        - project#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
    }
    CollaborationController ..> NotificationService : reads / marks read
    CollaborationController ..> NotificationPreferenceService : sets preferences
    CollaborationController ..> ReviewService : lists review queue
    CollaborationController ..> DecisionService : lists inbox
    CollaborationController ..> AuthorizationService : checks access
    CollaborationController ..> AuthenticationService : validates session
    NotificationService ..> NotificationPreferenceService : resolves settings
    NotificationService ..> Notification : creates / marks read
    NotificationService ..> DeliveryAttempt : queues / retries
    NotificationPreferenceService ..> NotificationPreference : updates
    CommentService ..> Discussion : anchors
    ReviewService ..> ReviewComment : lists queue
    ReviewService ..> Membership : reads memberships
    Notification "1" *-- "0..*" DeliveryAttempt : deliveries
    Discussion "0..*" -- "1" Membership : author
```

## 8. Administration & Monitoring

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'background': '#ffffff', 'mainBkg': '#ffffff', 'primaryColor': '#ffffff', 'primaryBorderColor': '#000000', 'primaryTextColor': '#000000', 'lineColor': '#000000', 'textColor': '#000000', 'fontFamily': 'Arial'}}}%%
classDiagram
    class AdministrationController {
        <<controller>>
        +manage#95;users(input : UserAdminInput) void
        +get#95;user#95;detail(user#95;id : UUID) UserDetail
        +grant#95;tenant#95;admin(user#95;id : UUID) void
        +revoke#95;tenant#95;admin(user#95;id : UUID) void
        +list#95;all#95;projects() ProjectMetadata [0..∗]
        +configure#95;model(input : ModelInput) void
        +configure#95;engine(input : EngineInput) void
        +view#95;overview() PlatformOverview
        +view#95;usage(filter : UsageFilter) UsageReport
        +view#95;audit(filter : AuditFilter) AuditEvent [0..∗]
        +view#95;logs(filter : LogFilter) LogEntry [0..∗]
        +view#95;health() HealthSnapshot
        +acknowledge#95;alert(alert#95;id : UUID) void
        +view#95;metrics(run#95;id : UUID) OperatingMetrics
        +push#95;update(event : DomainEvent) void
    }
    class AdministrationService {
        <<service>>
        +update#95;user(input : UserAdminInput) User
        +get#95;user#95;detail(user#95;id : UUID) UserDetail
        +grant#95;tenant#95;admin(user#95;id : UUID) void
        +revoke#95;tenant#95;admin(user#95;id : UUID) void
        +list#95;project#95;metadata() ProjectMetadata [0..∗]
        +configure#95;model(input : ModelInput) ModelOffering
        +configure#95;engine(input : EngineInput) void
        +set#95;default#95;budget(amount : Decimal) void
        +require#95;tenant#95;admin(user#95;id : UUID) void
    }
    class SecretService {
        <<service>>
        +seal(value : String) CredentialRef
        +rotate(ref : CredentialRef, value : String) void
        +resolve#95;for#95;execution(ref : CredentialRef) Secret
        -prevent#95;secret#95;disclosure() void
    }
    class MonitoringService {
        <<service>>
        +overview() PlatformOverview
        +usage(filter : UsageFilter) UsageReport
        +read#95;audit(filter : AuditFilter) AuditEvent [0..∗]
        +logs(filter : LogFilter) LogEntry [0..∗]
        +health() HealthSnapshot
        +acknowledge#95;alert(alert#95;id : UUID) void
        +metrics(run#95;id : UUID) OperatingMetrics
        +on#95;monitoring#95;event(event : MonitoringEvent) void
        +require#95;models#95;and#95;credentials(run#95;id : UUID) void
    }
    class ModelProvider {
        <<external>>
        +test#95;model(profile#95;ref : CredentialRef) CheckResult
    }
    class IdentityService {
        <<service>>
        +request#95;role#95;change(user#95;id : UUID, change : RoleChange) ApprovalRequest
        +apply#95;receipt(receipt : AuthorityReceipt) void
    }
    class ApprovalService {
        <<service>>
        +create#95;approval#95;request(kind : String, digest : String) ApprovalRequest
        +vote(request#95;id : UUID) AuthorityReceipt
    }
    class Tenant {
        <<entity>>
        - id : UUID
        - status : String
    }
    class User {
        <<entity>>
        - id : UUID
        - status : String
        - email : String
        - is#95;tenant#95;admin : Boolean
    }
    class Provider {
        <<entity>>
        - id : UUID
        - status : String
    }
    class ModelOffering {
        <<entity>>
        - id : UUID
        - provider#95;id : UUID
        - status : String
    }
    class CredentialRef {
        <<entity>>
        - id : UUID
        - status : String
    }
    class CredentialBinding {
        <<entity>>
        - id : UUID
        - credential#95;ref#95;id : UUID
        - project#95;id : UUID
        - status : String
        - valid#95;from : DateTime
        - valid#95;until : DateTime [0..1]
        - reason : String
        - granted#95;by : UUID
    }
    class CredentialLease {
        <<entity>>
        - id : UUID
        - credential#95;binding#95;id : UUID
    }
    class RunAttempt {
        <<entity>>
        - id : UUID
        - run#95;request#95;id : UUID
        - status : String
    }
    class RunTimelineEntry {
        <<entity>>
        - id : UUID
        - run#95;request#95;id : UUID
        - run#95;plan#95;step#95;id : UUID
    }
    class UsageEvent {
        <<entity>>
        - id : UUID
        - run#95;attempt#95;id : UUID
    }
    class LedgerEntry {
        <<entity>>
        - id : UUID
        - usage#95;event#95;id : UUID
        - budget#95;reservation#95;id : UUID
    }
    class AuditEvent {
        <<entity>>
        - id : UUID
        - user#95;id : UUID
        - audit#95;checkpoint#95;id : UUID
        - action : String
        - time : DateTime
    }
    class AuditCheckpoint {
        <<entity>>
        - id : UUID
    }
    class Incident {
        <<entity>>
        - id : UUID
        - status : String
    }
    AdministrationController ..> AdministrationService : configures platform
    AdministrationController ..> MonitoringService : reads operation
    AdministrationController ..> IdentityService : changes Tenant Admin
    IdentityService ..> ApprovalService : requests approval
    AdministrationService ..> SecretService : seals keys
    AdministrationService ..> ModelProvider : tests model
    AdministrationService ..> User : manages accounts
    AdministrationService ..> ModelOffering : configures models
    SecretService ..> CredentialBinding : binds credential
    SecretService ..> CredentialRef : seals / rotates
    SecretService ..> CredentialLease : leases to run
    MonitoringService ..> RunAttempt : checks before start
    MonitoringService ..> RunTimelineEntry : records failure
    MonitoringService ..> UsageEvent : reads usage
    MonitoringService ..> LedgerEntry : reads charges
    MonitoringService ..> AuditEvent : reads audit
    MonitoringService ..> AuditCheckpoint : verifies chain
    MonitoringService ..> Incident : raises / acknowledges
    Tenant "1" -- "0..*" User : users
    Provider "1" *-- "0..*" ModelOffering : offerings
    CredentialRef "1" -- "0..*" CredentialBinding : bindings
    CredentialRef "1" -- "0..*" CredentialLease : leases
    UsageEvent "1" -- "0..*" LedgerEntry : charges
    AuditCheckpoint "1" -- "0..*" AuditEvent : covers
```
