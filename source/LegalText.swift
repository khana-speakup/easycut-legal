import Foundation

/// One heading of a legal document, with its text and an optional list.
public struct LegalSection: Equatable, Sendable {
    public var title: String
    public var body: [String]
    public var points: [String]

    init(_ title: String, _ body: [String] = [], points: [String] = []) {
        self.title = title
        self.body = body
        self.points = points
    }
}

/// The privacy policy and the terms, as shown in the app.
///
/// These describe what the code does. When a change adds a permission, a network call or a new kind of
/// stored data, change this text, `updated`, `PrivacyInfo.xcprivacy` and the App Store privacy answers too.
/// `python3 scripts/make-legal-page.py` turns this file into the web page, so keep every text as a `tr` pair.
public enum LegalDocument: String, CaseIterable, Identifiable, Sendable {
    case privacy, terms

    public var id: String { rawValue }

    public static var updated: String { tr("มีผลตั้งแต่ 29 ธันวาคม 2026", "Effective December 29, 2026") }

    /// Apple's standard licence for App Store apps, which the terms build on.
    public static let appleLicenseURL = URL(string: "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/")!

    /// Where people write for help. Also written out in the contact section below.
    public static let contactEmail = "luckysnap.support@gmail.com"

    public var title: String {
        switch self {
        case .privacy: return tr("นโยบายความเป็นส่วนตัว", "Privacy Policy")
        case .terms: return tr("ข้อกำหนดการใช้งาน", "Terms of Use")
        }
    }

    public var summary: String {
        switch self {
        case .privacy:
            return tr("เราไม่เก็บข้อมูลของคุณ วิดีโอ รูป เสียง และโปรเจกต์ทั้งหมดอยู่ใน iPhone ของคุณ แอพไม่มีบัญชีผู้ใช้ ไม่มีโฆษณา ไม่มีการติดตาม และไม่มีเซิร์ฟเวอร์ของเรา", "We don't collect your data. Your videos, photos, audio and projects all stay on your iPhone. The app has no user accounts, no ads, no tracking and no server of ours.")
        case .terms:
            return tr("ข้อกำหนดนี้เป็นข้อตกลงระหว่างคุณกับผู้พัฒนา EasyCutting การใช้แอพถือว่าคุณยอมรับข้อกำหนดนี้", "These terms are an agreement between you and the developer of EasyCutting. By using the app, you accept them.")
        }
    }

    public var sections: [LegalSection] {
        switch self {
        case .privacy: return Self.privacySections
        case .terms: return Self.termsSections
        }
    }

    // MARK: Privacy

    private static var privacySections: [LegalSection] {
        [
            LegalSection(
                tr("สิ่งที่แอพเก็บไว้ในเครื่องของคุณ", "What the app keeps on your device"),
                [tr("แอพต้องเก็บข้อมูลเหล่านี้ไว้ใน iPhone เพื่อให้ตัดต่อได้ เราไม่ได้รับและมองไม่เห็นข้อมูลนี้", "The app has to keep these on your iPhone so you can edit. We don't receive them and can't see them.")],
                points: [
                    tr("สำเนาของวิดีโอและไฟล์เพลงที่คุณเลือกเข้ามา", "Copies of the videos and music files you choose"),
                    tr("คลิปวิดีโอที่แอพสร้างจากรูปที่คุณเลือก", "Video clips the app makes from photos you choose"),
                    tr("เสียงพากย์ที่คุณอัดในแอพ", "Voiceovers you record in the app"),
                    tr("ไฟล์ที่แอพสร้างระหว่างตัดต่อ เช่น คลิปเล่นย้อน ภาพหยุด และเสียงที่ลดเสียงรบกวนแล้ว", "Files made while editing, such as reversed clips, freeze frames and noise-reduced audio"),
                    tr("โปรเจกต์ของคุณ เช่น ชื่อ ข้อความ คำบรรยาย และการตัดต่อ", "Your projects, including names, text, captions and edits"),
                    tr("ภาษาที่คุณเลือกใช้ในแอพ", "The language you chose for the app")
                ]
            ),
            LegalSection(
                tr("สิทธิ์ที่แอพขอ", "Permissions the app asks for"),
                [tr("iOS จะถามคุณก่อนเมื่อใช้ฟีเจอร์นั้นครั้งแรก คุณปฏิเสธได้ และส่วนอื่นของแอพยังใช้ได้ตามปกติ", "iOS asks you the first time you use the feature. You can say no, and the rest of the app keeps working.")],
                points: [
                    tr("ไมโครโฟน: ใช้เฉพาะตอนคุณกดอัดเสียงพากย์", "Microphone: used only while you record a voiceover"),
                    tr("การรู้จำเสียงพูด: ใช้สร้างคำบรรยายจากเสียงในวิดีโอ ประมวลผลในเครื่องเท่านั้น ระบบขอสิทธิ์นี้เฉพาะ iOS 25 และเก่ากว่า", "Speech recognition: used to make captions from the sound in your video, processed only on the device. iOS asks for this permission only on iOS 25 and earlier"),
                    tr("เพิ่มรูปภาพลงในคลัง: ใช้บันทึกวิดีโอที่ Export แล้ว สิทธิ์นี้เพิ่มไฟล์ได้อย่างเดียว อ่านคลังรูปของคุณไม่ได้", "Add to Photos: used to save videos you export. This permission can only add files; it can't read your photo library")
                ]
            ),
            LegalSection(
                tr("รูป วิดีโอ และไฟล์ที่คุณเลือก", "Photos, videos and files you choose"),
                [tr("คุณเลือกรูปและวิดีโอผ่านหน้าต่างของ iOS และเลือกเพลงผ่านแอพ Files แอพเห็นเฉพาะรายการที่คุณเลือก ไม่เห็นรายการอื่น จึงไม่ต้องขอสิทธิ์เข้าถึงคลังรูปทั้งหมด", "You choose photos and videos in a window run by iOS, and music from the Files app. The app sees only the items you choose and nothing else, so it doesn't ask for access to your whole library.")]
            ),
            LegalSection(
                tr("การวิเคราะห์ภาพและเสียง", "Analyzing pictures and sound"),
                [tr("การตัดอัตโนมัติ คำบรรยาย ลดเสียงรบกวน และเปลี่ยนพื้นหลัง ทำงานในเครื่องทั้งหมด การเปลี่ยนพื้นหลังหาเพียงว่าส่วนไหนของภาพเป็นคน ไม่ระบุว่าเป็นใคร และไม่เก็บข้อมูลใบหน้า", "Auto cut, captions, noise reduction and background change all run on the device. Background change only finds which part of the picture is a person. It doesn't identify anyone and keeps no face data."),
                 tr("แอพไม่ใช้บริการ AI ของบุคคลที่สาม และไม่ส่งข้อมูลของคุณให้บริการ AI ใด การวิเคราะห์ใช้เครื่องมือที่มาพร้อม iOS ส่วน EditPilot อ่านคำสั่งที่คุณพิมพ์ภายในเครื่อง", "The app uses no third-party AI service and sends none of your data to any AI service. The analysis uses tools built into iOS, and EditPilot reads the commands you type on the device.")]
            ),
            LegalSection(
                tr("เมื่อไรที่มีการใช้อินเทอร์เน็ต", "When the internet is used"),
                [tr("แอพไม่ส่งวิดีโอ รูป เสียง หรือโปรเจกต์ของคุณออกไปไหน การเชื่อมต่อมีเฉพาะกับบริการของ Apple ดังนี้", "The app never sends your videos, photos, audio or projects anywhere. It connects only to Apple's services, for the following:")],
                points: [
                    tr("App Store: แสดงราคา ซื้อ และตรวจสอบหรือกู้คืนสิทธิ์ Pro", "App Store: to show prices, buy Pro, and check or restore your purchase"),
                    tr("โมเดลภาษา: iOS อาจดาวน์โหลดโมเดลถอดเสียงจาก Apple ในครั้งแรกที่สร้างคำบรรยาย", "Speech model: iOS may download a speech model from Apple the first time you make captions"),
                    tr("รูปใน iCloud: ถ้ารายการที่คุณเลือกอยู่ใน iCloud iOS จะดาวน์โหลดลงเครื่องให้", "iCloud Photos: if an item you choose is stored in iCloud, iOS downloads it to your device")
                ]
            ),
            LegalSection(
                tr("การซื้อ Pro", "Buying Pro"),
                [tr("Apple เป็นผู้รับชำระเงิน เราไม่เห็นชื่อ บัตร หรือ Apple ID ของคุณ แอพรู้เพียงว่าสิทธิ์ Pro ใช้งานได้หรือไม่ และ Apple ส่งรายงานยอดขายรวมที่ไม่ระบุตัวคุณให้เรา", "Apple handles the payment. We don't see your name, card or Apple ID. The app only learns whether Pro is active, and Apple gives us sales reports that don't identify you.")]
            ),
            LegalSection(
                tr("การแชร์ข้อมูลกับผู้อื่น", "Sharing with others"),
                [
                    tr("เราไม่ขายและไม่แชร์ข้อมูลของคุณ เพราะเราไม่มีข้อมูลนั้น แอพไม่มีเครื่องมือวิเคราะห์หรือโฆษณาของบุคคลที่สาม", "We don't sell or share your data, because we don't have it. The app contains no third-party analytics or advertising tools."),
                    tr("ถ้าคุณกดแชร์วิดีโอไปยังแอพอื่น วิดีโอนั้นจะอยู่ภายใต้นโยบายของแอพที่คุณเลือก", "If you share a video to another app, that app's policy applies to the video."),
                    tr("ถ้าคุณเปิดให้ iPhone แชร์ข้อมูลวิเคราะห์กับผู้พัฒนาแอพ Apple อาจส่งรายงานแอพค้างและสถิติการใช้งานที่ไม่ระบุตัวคุณให้เรา ปิดได้ใน การตั้งค่า > ความเป็นส่วนตัวและความปลอดภัย > การวิเคราะห์และการปรับปรุง", "If your iPhone is set to share analytics with app developers, Apple may send us crash reports and usage statistics that don't identify you. You can turn this off in Settings > Privacy & Security > Analytics & Improvements.")
                ]
            ),
            LegalSection(
                tr("การเก็บรักษา ลบข้อมูล และยกเลิกสิทธิ์", "Keeping data, deleting it and withdrawing permission"),
                points: [
                    tr("ข้อมูลอยู่ในเครื่องจนกว่าคุณจะลบ", "Data stays on your device until you delete it"),
                    tr("ลบโปรเจกต์: กดค้างที่โปรเจกต์ในหน้าแรก ไฟล์ที่ไม่มีโปรเจกต์อื่นใช้จะถูกลบไปด้วย", "Delete a project: touch and hold it on the home screen. Files that no other project uses are deleted too"),
                    tr("ลบทั้งหมด: ลบแอพออกจาก iPhone วิดีโอที่บันทึกลง Photos แล้วจะยังอยู่", "Delete everything: remove the app from your iPhone. Videos already saved to Photos stay there"),
                    tr("ยกเลิกสิทธิ์: ปิดได้ทุกเมื่อใน การตั้งค่า > EasyCutting", "Withdraw a permission: turn it off anytime in Settings > EasyCutting"),
                    tr("ถ้าคุณเปิดข้อมูลสำรอง iCloud หรือสำรองลงคอมพิวเตอร์ ข้อมูลของแอพอาจอยู่ในข้อมูลสำรองของคุณ ซึ่งคุณจัดการเองได้", "If you use iCloud Backup or back up to a computer, the app's data may be in your own backup, which you control")
                ]
            ),
            LegalSection(
                tr("เด็ก", "Children"),
                [tr("เราไม่เก็บข้อมูลจากใคร รวมถึงเด็ก", "We don't collect data from anyone, including children.")]
            ),
            LegalSection(
                tr("การเปลี่ยนแปลงนโยบาย", "Changes to this policy"),
                [tr("ถ้าแอพเริ่มเก็บหรือส่งข้อมูลใดเพิ่ม เราจะแก้นโยบายนี้และวันที่ด้านบนก่อน และจะขอความยินยอมจากคุณเมื่อจำเป็น", "If the app ever starts to collect or send more data, we will first update this policy and its date, and ask for your consent where it is needed.")]
            ),
            contactSection
        ]
    }

    // MARK: Terms

    private static var termsSections: [LegalSection] {
        [
            LegalSection(
                tr("สิทธิ์ในการใช้แอพ", "Your license to use the app"),
                [tr("คุณใช้แอพได้ตามสัญญาอนุญาตมาตรฐานของ Apple สำหรับแอพใน App Store (Standard EULA) ข้อกำหนดนี้เพิ่มเติมจากสัญญานั้น ถ้าขัดกันให้ใช้สัญญาของ Apple", "You may use the app under Apple's standard license for App Store apps (Standard EULA). These terms add to that license. If the two conflict, Apple's license applies.")]
            ),
            LegalSection(
                tr("ผลงานของคุณเป็นของคุณ", "Your work is yours"),
                [
                    tr("เราไม่อ้างสิทธิ์ใดๆ ในวิดีโอ รูป เสียง หรือผลงานที่คุณสร้าง คุณใช้ผลงานเพื่อการค้าได้ และแอพไม่ใส่ลายน้ำ", "We claim no rights in your videos, photos, audio or anything you make. You may use your work commercially, and the app adds no watermark."),
                    tr("คุณต้องมีสิทธิ์ใช้วิดีโอ รูป และเพลงที่นำเข้ามา และควรได้รับความยินยอมจากคนที่อยู่ในภาพหรือเสียงเมื่อกฎหมายกำหนด", "You must have the right to use the videos, photos and music you bring in, and consent from the people seen or heard in them where the law requires it.")
                ]
            ),
            LegalSection(
                tr("การใช้งานที่ห้าม", "What you may not do"),
                [tr("ห้ามใช้แอพทำสิ่งผิดกฎหมาย ละเมิดลิขสิทธิ์หรือความเป็นส่วนตัวของผู้อื่น หรือพยายามเลี่ยงระบบการซื้อ Pro", "Don't use the app to break the law, to violate other people's copyright or privacy, or to get around the purchase of Pro.")]
            ),
            LegalSection(
                tr("EasyCut Pro และการชำระเงิน", "EasyCut Pro and payment"),
                [tr("แอพใช้ได้ฟรี Pro เปิดฟีเจอร์ผสมและตัดต่ออัตโนมัติ และรูปนิ่งเป็นวิดีโอ มีสองแบบ ราคาที่ใช้จริงคือราคาที่แสดงก่อนยืนยันการซื้อ", "The app is free to use. Pro unlocks Auto mix & cut and Photos to video. There are two plans, and the price that applies is the one shown before you confirm.")],
                points: [
                    tr("รายเดือน: สมัครสมาชิก 1 เดือน ต่ออายุอัตโนมัติจนกว่าจะยกเลิก", "Monthly: a one-month subscription that renews automatically until you cancel"),
                    tr("ซื้อขาด: จ่ายครั้งเดียว ใช้ฟีเจอร์ Pro ที่ทำงานในเครื่องได้ตลอดด้วย Apple ID ที่ซื้อ รวมถึงที่เพิ่มเข้ามาภายหลัง", "Lifetime: a single payment for the Pro features that run on the device, including ones added later, on the Apple ID that bought it"),
                    tr("Apple เรียกเก็บเงินจากบัญชี Apple ของคุณเมื่อยืนยันการซื้อ และเรียกเก็บค่าต่ออายุภายใน 24 ชั่วโมงก่อนหมดรอบ", "Apple charges your Apple account when you confirm, and charges each renewal within 24 hours before the current period ends"),
                    tr("ยกเลิกได้ใน การตั้งค่า > ชื่อของคุณ > การสมัครรับ อย่างน้อย 24 ชั่วโมงก่อนหมดรอบ และใช้ Pro ต่อได้จนจบรอบที่จ่ายไว้", "Cancel in Settings > your name > Subscriptions at least 24 hours before the period ends. Pro keeps working until the end of the period you paid for"),
                    tr("ซื้อขาดแล้วไม่ได้ยกเลิกรายเดือนให้ ถ้ามีรายเดือนอยู่ต้องยกเลิกเอง", "Buying lifetime doesn't cancel a monthly plan. If you have one, cancel it yourself"),
                    tr("Apple เป็นผู้พิจารณาคืนเงิน ขอได้ที่ reportaproblem.apple.com", "Apple decides on refunds. Ask at reportaproblem.apple.com")
                ]
            ),
            LegalSection(
                tr("ผลลัพธ์จากระบบอัตโนมัติ", "Automatic results"),
                [tr("คำบรรยาย การตัดอัตโนมัติ และการแยกพื้นหลังอาจผิดพลาดได้ โปรดตรวจผลงานก่อนเผยแพร่", "Captions, automatic cuts and background separation can be wrong. Check your work before you publish it.")]
            ),
            LegalSection(
                tr("การสำรองข้อมูล", "Backups"),
                [tr("โปรเจกต์อยู่ในเครื่องของคุณเท่านั้น ถ้าลบโปรเจกต์ ลบแอพ หรือเครื่องหาย เรากู้คืนให้ไม่ได้ โปรดเก็บต้นฉบับและ Export งานสำคัญไว้", "Projects exist only on your device. If you delete a project or the app, or lose the device, we can't recover them. Keep your originals and export important work.")]
            ),
            LegalSection(
                tr("การรับประกันและความรับผิด", "Warranty and liability"),
                [tr("เราให้บริการแอพตามสภาพที่เป็นอยู่ และไม่รับประกันว่าจะไม่มีข้อผิดพลาด ความรับผิดของเราจำกัดเท่าที่กฎหมายอนุญาต ข้อกำหนดนี้ไม่ตัดสิทธิ์ผู้บริโภคที่คุณมีตามกฎหมาย", "The app is provided as is, and we don't promise it is free of errors. Our liability is limited as far as the law allows. Nothing here takes away the consumer rights the law gives you.")]
            ),
            LegalSection(
                tr("การเปลี่ยนแปลงและการยุติ", "Changes and ending"),
                [tr("เราอาจปรับแอพหรือข้อกำหนดนี้ และจะแสดงฉบับล่าสุดพร้อมวันที่ในแอพ คุณเลิกใช้ได้ทุกเมื่อโดยลบแอพ แต่การลบแอพไม่ได้ยกเลิกสมาชิกรายเดือน ต้องยกเลิกใน การตั้งค่า", "We may change the app or these terms, and the app always shows the latest version with its date. You can stop at any time by deleting the app, but that doesn't cancel a monthly plan. Cancel it in Settings.")]
            ),
            contactSection
        ]
    }

    private static var contactSection: LegalSection {
        LegalSection(
            tr("ติดต่อเรา", "Contact us"),
            [tr("มีคำถามเรื่องนี้ หรือต้องการความช่วยเหลือ ติดต่อผู้พัฒนาได้ที่ luckysnap.support@gmail.com", "For questions about this, or for help, contact the developer at luckysnap.support@gmail.com.")]
        )
    }
}
