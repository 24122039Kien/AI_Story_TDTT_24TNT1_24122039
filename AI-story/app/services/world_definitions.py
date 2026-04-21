from __future__ import annotations
from app.domain.models import WorldDefinition


WORLD_REGISTRY: dict[str, WorldDefinition] = {

    # ═══════════════════════════════════════════════════════════
    # 1. ELDORIA TÀN TRO — Dark Fantasy Tây Phương
    # ═══════════════════════════════════════════════════════════
    "dark_fantasy": WorldDefinition(
        world_id="dark_fantasy",
        name="Eldoria Tàn Tro",
        genre="dark fantasy",
        tone="u ám, bí ẩn, căng thẳng, không có anh hùng thực sự",
        core_theme="suy tàn, bí mật bị chôn vùi, và cái giá của quyền lực",
        world_lore=(
            "Eldoria từng là đế chế ma thuật hùng mạnh nhất lục địa, cai trị bởi Hội Đồng "
            "Bảy Ngọn Lửa — bảy pháp sư tối cao nắm giữ bảy viên Tinh Thể Nguồn. "
            "Ba mươi năm trước, Cuộc Chiến Tro Bụi nổ ra khi một trong bảy pháp sư phản bội, "
            "kích hoạt Lời Nguyền Quên Lãng khiến cả lục địa chìm vào hỗn loạn. "
            "Nay các thành phố lớn đã sụp đổ, ma thuật bị xem là tà đạo, và những sinh vật "
            "dị thường bắt đầu xuất hiện từ các vết nứt thực tại."
        ),
        notable_regions=[
            "Thành Phế Tích Vàng Son (thủ đô cũ, nay là mê cung đổ nát với những bẫy ma thuật còn hoạt động)",
            "Đồng Hoang Tro Bụi (vùng đất bị nguyền rủa, không cây nào mọc được, thỉnh thoảng xuất hiện bóng ma binh lính cũ)",
            "Rừng Thì Thầm (rừng cổ thụ mà cây cối biết nói, ẩn náu của các phù thủy trốn tránh giáo hội)",
            "Làng Tro (khu định cư nhỏ của thường dân sống sót, thường xuyên bị tàn phá bởi quái vật và cướp bóc)",
            "Tu Viện Sắt Đen (pháo đài của Giáo Hội Tro Tàn, nơi giam giữ và thẩm vấn những kẻ bị nghi dùng ma thuật)",
            "Hầm Mỏ Sâu Thẳm (mỏ khoáng sản cũ, nay là hang ổ của sinh vật địa ngục và nhóm trộm mộ)",
            "Cảng Rỉ Sét (hải cảng duy nhất còn hoạt động, trung tâm của buôn bán chợ đen và thông tin mật)",
            "Tháp Gương Vỡ (một trong bảy tháp ma thuật cũ, hiện phát ra ánh sáng bất thường vào ban đêm)",
        ],
        factions=[
            "Giáo Hội Tro Tàn: tổ chức tôn giáo cực đoan, tin rằng ma thuật là nguồn gốc mọi tai họa, "
            "đang truy lùng và tiêu diệt bất kỳ ai sở hữu năng lực ma thuật",
            "Thợ Săn Dị Giáo: lính đánh thuê của giáo hội, được huấn luyện đặc biệt để chống lại "
            "ma thuật, nhưng một số thành viên bí mật sử dụng chính thứ họ được sai đi tiêu diệt",
            "Quý Tộc Suy Tàn: các lãnh chúa địa phương tranh giành quyền lực trên tàn tro đế chế cũ, "
            "sẵn sàng liên minh với bất kỳ ai — kể cả quái vật — nếu có lợi",
            "Hội Chợ Đen Bóng Tối: mạng lưới buôn bán ngầm chuyên giao dịch cổ vật ma thuật, thông tin mật "
            "và danh tính giả, hoạt động ở Cảng Rỉ Sét",
            "Những Kẻ Sống Sót Từ Hội Đồng: các pháp sư còn lại từ thời kỳ cũ, ẩn náu và rải rác khắp nơi, "
            "mỗi người có động cơ riêng — một số muốn khôi phục trật tự cũ, số khác muốn chôn vùi nó mãi mãi",
        ],
        danger_types=[
            "Tà Vật Vết Nứt: sinh vật chui ra từ các vết nứt thực tại, không thể giết bằng vũ khí thường",
            "Bóng Ma Binh Lính: linh hồn không siêu thoát của binh lính tử trận, lặp lại hành động cuối đời",
            "Bệnh Dịch Tro: căn bệnh lây qua tiếp xúc với đất bị nguyền rủa, gây mất trí nhớ dần dần",
            "Phản Bội Nội Bộ: kẻ thù nguy hiểm nhất thường là người đồng hành",
            "Bẫy Ma Thuật Cổ: các bẫy từ thời đế chế vẫn hoạt động, được kích hoạt bởi sự hiện diện của con người",
        ],
        rules=[
            "Ma thuật luôn có cái giá — mỗi lần sử dụng để lại dấu vết trên cơ thể và tâm trí",
            "Người lạ đều bị nghi ngờ cho đến khi chứng minh được mình vô hại",
            "Thông tin có giá hơn vàng — không ai chia sẻ miễn phí",
            "Giáo hội có mặt ở khắp nơi — một số người tưởng là bạn có thể là mật thám",
            "Những vật cổ từ thời đế chế thường mang năng lực nhưng đi kèm lời nguyền",
            "Đêm xuống là lúc các vết nứt thực tại mở rộng — di chuyển ban đêm cực kỳ nguy hiểm",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 2. CỬU CHÂU HUYỄN MỘNG — Tiên Hiệp / Wuxia Đông Phương
    # ═══════════════════════════════════════════════════════════
    "mythic_east": WorldDefinition(
        world_id="mythic_east",
        name="Cửu Châu Huyễn Mộng",
        genre="tiên hiệp / wuxia",
        tone="trầm mặc, huyền bí, cổ phong, đậm chất nhân quả",
        core_theme="thiên mệnh, nhân quả, tranh đoạt giữa các thế lực cổ đại",
        world_lore=(
            "Cửu Châu là chín vùng đất do chín gia tộc thần thánh cai quản từ thời Khai Thiên. "
            "Mười năm trước, Thiên Đình sụp đổ sau khi Thiên Đế đột ngột mất tích, "
            "để lại Thiên Thư — cuốn sách chứa bí mật vận hành vũ trụ — rơi vào nơi không ai biết. "
            "Nay các tông môn, triều đình và thế lực tà đạo đều đang tìm kiếm Thiên Thư, "
            "trong khi ranh giới giữa cõi người và cõi âm ngày càng mờ nhạt."
        ),
        notable_regions=[
            "Kinh Thành Vạn Hoa (kinh đô của triều đình nhân tộc, hào nhoáng bề ngoài nhưng đầy âm mưu trong cung cấm)",
            "Thiên Sơn Tuyết Đỉnh (nơi ẩn cư của các cao nhân tu luyện, không khí loãng đến mức kẻ phàm tục không thể thở)",
            "Vạn Ma Trũng (vùng đất bị lời nguyền bao phủ, nơi tà khí tụ tập, cũng là cổng vào cõi âm)",
            "Thị Trấn Giao Thương Lưu Sa (thị trấn giữa sa mạc, điểm gặp gỡ của mọi thế lực, luật pháp không với tới được nơi đây)",
            "Rừng Trúc Ngàn Năm (khu rừng linh thiêng của Trúc Lâm Tông, mỗi cây trúc đều là một linh hồn được phong ấn)",
            "Hải Cảng Vô Sắc (cảng biển nơi các thương nhân từ lục địa xa xôi tới, cũng là nơi buôn bán linh thảo và cổ vật cấm)",
            "Phế Đô Thần Long (kinh đô cũ của đế chế trước, nay là di tích với những linh trận vẫn còn hoạt động)",
            "Động Thiên Bí Cảnh (một trong chín cánh cổng dẫn vào không gian tu luyện đặc biệt, xuất hiện ngẫu nhiên và không thể đoán trước)",
        ],
        factions=[
            "Chính Đạo Tam Tông: liên minh ba tông môn lớn nhất — Thái Hư Kiếm Tông, Liên Hoa Phật Viện, Thiên Nhãn Đạo Quán — "
            "tự xưng bảo vệ trật tự nhưng thực ra đang tranh giành Thiên Thư",
            "Triều Đình Vạn Hoa: chính quyền của nhân tộc, đang suy yếu nghiêm trọng nhưng vẫn kiểm soát quân đội và kinh tế",
            "Tà Đạo Huyết Nguyệt: tổ chức tà tu luyện bằng cách hấp thụ linh lực người khác, "
            "hoạt động bí mật nhưng có mạng lưới nội gián cắm sâu vào chính đạo",
            "Thương Hội Vô Sắc: tập đoàn thương nhân kiểm soát dòng chảy thông tin và hàng hóa linh thiêng, "
            "không đứng về phía nào nhưng bán thông tin cho tất cả",
            "Di Tộc Cổ Thần: hậu duệ của các sinh vật thần thánh thời Khai Thiên, sống ẩn dật và coi Thiên Thư "
            "là thứ cần bị phá hủy chứ không phải chiếm đoạt",
        ],
        danger_types=[
            "Ma Đầu Tu Tà: những kẻ tu luyện bằng cách hút linh lực người khác, ngoại hình bình thường nhưng mắt có màu máu",
            "Linh Thú Mất Kiểm Soát: thú linh bị kích động bởi sự suy yếu của Thiên Đình, tấn công vô tội vạ",
            "Bẫy Linh Trận Cổ Đại: các mảnh linh trận từ thời Khai Thiên vẫn hoạt động, kích hoạt bởi linh lực",
            "Âm Binh Cõi Âm: khi ranh giới cõi âm mờ đi, các hồn ma tràn ra cõi dương",
            "Gián Điệp Nội Bộ: mỗi tổ chức đều có kẻ hai mang, không ai có thể tin hoàn toàn",
        ],
        rules=[
            "Tu vi cao hơn không đồng nghĩa với tư cách tốt hơn — nhiều cao nhân là kẻ xấu xa nhất",
            "Thiên mệnh luôn để lại dấu vết — một cuộc gặp gỡ tình cờ thường có mục đích sâu xa hơn",
            "Lời hứa trong giới tu luyện nặng hơn mạng người — bội ước sẽ để lại tâm ma",
            "Cổ vật không tự nhiên xuất hiện — ai đó đã đặt nó ở đó với mục đích",
            "Linh khí tụ nơi có người mạnh — nơi nào yên tĩnh quá thường là đã bị hút cạn",
            "Kẻ nào tìm Thiên Thư đều bị mọi thế lực nhòm ngó — biết quá nhiều là một gánh nặng",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 3. VÙNG ĐẤT CUỐI TRỜI — Post-Apocalyptic Viễn Tây
    # ═══════════════════════════════════════════════════════════
    "wasteland": WorldDefinition(
        world_id="wasteland",
        name="Vùng Đất Cuối Trời",
        genre="post-apocalyptic / viễn tây hoang tàn",
        tone="khắc nghiệt, cô đơn, sinh tử treo trên từng bước chân",
        core_theme="sự sống sót, lòng người khi văn minh sụp đổ, và liệu nhân tính còn đáng giữ không",
        world_lore=(
            "Hai mươi năm trước, Ngày Phán Xét xảy ra khi một chuỗi phản ứng hạt nhân và dịch bệnh sinh học "
            "xóa sổ 90% dân số thế giới. Những gì còn lại là các cộng đồng nhỏ lẻ sống sót "
            "trong hoang tàn, tranh nhau nguồn nước, thực phẩm và thuốc men. "
            "Một số nơi phát triển thành pháo đài cai trị bằng sắt thép, số khác "
            "biến thành băng cướp lưu động. Tin đồn về một nơi gọi là 'Thánh Địa' — "
            "vùng đất không bị ô nhiễm với đất đai màu mỡ — lan truyền khắp nơi "
            "nhưng chưa ai tìm thấy."
        ),
        notable_regions=[
            "Pháo Đài Thép Gỉ (cộng đồng lớn nhất, cai trị bởi Hội Đồng Vũ Khí, luật lệ tàn nhẫn nhưng ít nhất có trật tự)",
            "Chợ Trời Bụi Đỏ (khu chợ trao đổi ngoài trời giữa sa mạc, không ai sở hữu, mọi thứ đều có thể mua bán)",
            "Đồng Bằng Xạ Quang (vùng đất bị nhiễm phóng xạ nặng, nguy hiểm nhưng chứa kho vũ khí cũ và công nghệ trước ngày tận thế)",
            "Khu Dân Cư Ẩn Dưới Lòng Đất (một mạng lưới hầm ngầm nơi những người không muốn bị ai kiểm soát sinh sống, thiếu ánh sáng và không khí)",
            "Cầu Vượt Gãy (điểm giao thương độc đạo nối hai vùng, kiểm soát bởi băng thu phí khét tiếng tàn bạo)",
            "Trại Y Tế Di Động (một nhóm bác sĩ và y tá di chuyển khắp nơi cứu chữa người, được mọi phía tôn trọng nhưng cũng bị nhiều phía muốn bắt cóc)",
            "Tàn Tích Thành Phố Cũ (thành phố bị bỏ hoang với những tòa nhà cao tầng đổ nát, đầy cướp và đột biến gen)",
            "Hồ Nước Ngầm Bí Mật (nguồn nước ngọt duy nhất trong vùng bán kính 200km, vị trí được giữ bí mật bởi một bộ lạc nhỏ)",
        ],
        factions=[
            "Hội Đồng Vũ Khí: liên minh các thủ lĩnh quân sự kiểm soát Pháo Đài Thép Gỉ, "
            "cai trị bằng độc quyền vũ khí và thực phẩm, thu thuế bằng lao động cưỡng bức",
            "Bầy Sói Đỏ: băng cướp lưu động lớn nhất, không có căn cứ cố định, "
            "chuyên tấn công đoàn thương buôn và làng nhỏ không có khả năng tự vệ",
            "Huynh Đệ Thép: tổ chức tôn giáo thờ phụng công nghệ trước ngày tận thế như thần thánh, "
            "thu thập và sửa chữa công nghệ cũ, rất hữu ích nhưng có những nghi lễ kỳ quái",
            "Mạng Lưới Ngầm: tổ chức giải phóng nô lệ và người bị bắt cóc, "
            "hoạt động bí mật với mạng lưới liên lạc rộng khắp nhưng tài nguyên ít ỏi",
            "Bộ Lạc Hoang Dã: các nhóm người sống theo kiểu du mục, từ chối mọi thứ liên quan đến công nghệ cũ, "
            "có kiến thức sinh tồn vô song nhưng cực kỳ nghi ngờ người ngoài",
        ],
        danger_types=[
            "Đột Biến Phóng Xạ: sinh vật bị biến đổi gen bởi phóng xạ, thường to hơn và hung hãn hơn bình thường",
            "Cơn Bão Bụi Độc: bão cát mang theo hóa chất độc hại, có thể giết người trong vài giờ nếu không có mặt nạ",
            "Căn Bệnh Gỉ Sắt: bệnh do nước ô nhiễm, lây nhanh trong cộng đồng đông đúc",
            "Bẫy Cướp: các băng nhóm đặt bẫy trên đường mòn, bao gồm hố sập, dây thừng và mìn tự chế",
            "Nắng Hạn Cực Đoan: nhiệt độ ban ngày có thể đạt 60 độ C ở vùng sa mạc, hạn chế di chuyển ban ngày",
        ],
        rules=[
            "Nước là tiền tệ thực sự — ai kiểm soát nguồn nước kiểm soát tất cả",
            "Tin tưởng người lạ là xa xỉ phẩm mà nhiều người không thể tồn tại đủ lâu để hối hận",
            "Mọi thứ đều có thể trao đổi — kỹ năng, thông tin, lao động, thậm chí cả máu",
            "Nhóm sống, lẻ loi chết — đơn độc trong vùng đất này là án tử hình chậm",
            "Công nghệ trước ngày tận thế vừa là báu vật vừa là mục tiêu — ai thấy bạn có thứ quý giá sẽ thử lấy nó",
            "Thông tin về vị trí và lộ trình là bí mật sống còn — không bao giờ tiết lộ kế hoạch di chuyển với người lạ",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 4. BIỂN ĐEN VÔ TẬN — Hải Tặc / Biển Thần Kỳ
    # ═══════════════════════════════════════════════════════════
    "dark_sea": WorldDefinition(
        world_id="dark_sea",
        name="Biển Đen Vô Tận",
        genre="hải trình / dark nautical fantasy",
        tone="nguy hiểm rình rập, tự do tuyệt đối, mỗi chân trời ẩn chứa cả kho báu lẫn cái chết",
        core_theme="tự do và giá phải trả, ranh giới giữa dũng cảm và liều lĩnh",
        world_lore=(
            "Biển Đen Vô Tận là vùng biển bao la bao quanh lục địa Arkos, "
            "nơi các đế chế hàng hải tranh nhau tuyến đường thương mại và đảo chiến lược. "
            "Dưới đáy biển ngủ các cổ thần bị niêm phong từ thời tạo lập thế giới — "
            "đôi khi chúng thức giấc và kéo cả hạm đội xuống vực. "
            "Bản đồ chỉ đúng với người vẽ nó — biển thay đổi địa hình theo con nước và ý chí của các cổ thần."
        ),
        notable_regions=[
            "Cảng Tự Do Kaleth (thành phố cảng không thuộc đế chế nào, nơi mọi hải tặc, thương nhân và kẻ trốn nã đều được chào đón miễn là có tiền)",
            "Tam Giác Sương Mù (vùng biển bao phủ bởi sương mù vĩnh viễn, la bàn mất tác dụng, nhiều tàu vào không ra)",
            "Quần Đảo Xương Khô (chuỗi đảo nhỏ nơi các xác tàu nằm rải rác, cũng là nơi ẩn náu của hải tặc và căn cứ buôn lậu)",
            "Vùng Biển Đỏ (vùng nước có màu đỏ do tảo biển độc, cá ở đây độc nhưng người địa phương biết cách chế biến)",
            "Đảo Thiên Đường Mất Tích (đảo được vẽ trên tất cả bản đồ cổ nhưng không ai tìm được, được cho là nơi cất giữ Bản Đồ Cổ Thần)",
            "Vòng Xoáy Vĩnh Cửu (vùng nước xoáy khổng lồ cố định ở trung tâm biển, thỉnh thoảng nhả ra các vật thể từ thế giới khác)",
            "Pháo Đài Hải Quân Đế Chế Bắc (căn cứ quân sự lớn nhất trên biển, kiểm soát tuyến đường thương mại phía bắc bằng vũ lực)",
            "Làng Nổi Drifter (cộng đồng sống trên bè gỗ ghép lại, di chuyển theo dòng hải lưu, chuyên cứu vớt người đắm tàu)",
        ],
        factions=[
            "Hội Hải Tặc Cờ Đen: liên minh lỏng lẻo của các thuyền trưởng hải tặc, "
            "có bộ luật riêng và tòa án riêng, thù địch với mọi đế chế nhưng cũng hay đâm sau lưng nhau",
            "Đế Chế Hải Quân Bắc: cường quốc hàng hải lớn nhất, muốn kiểm soát toàn bộ tuyến thương mại, "
            "đang ráo riết truy lùng những tàu không treo cờ của họ",
            "Thương Hội Bảy Gió: liên minh thương nhân trung lập, trả tiền cho cả đế chế lẫn hải tặc để được an toàn, "
            "có đội tàu buôn vũ trang và mạng lưới thông tin đáng sợ",
            "Giáo Phái Cổ Thần: những người thờ phụng các sinh vật ngủ dưới đáy biển, "
            "tìm cách đánh thức chúng và tin rằng tận thế đại dương là sự thanh tẩy cần thiết",
            "Liên Minh Đảo Tự Do: liên kết của các đảo nhỏ từ chối thuần phục đế chế, "
            "thiếu lực lượng quân sự nhưng bù lại bằng địa hình hiểm trở và sự đoàn kết",
        ],
        danger_types=[
            "Cổ Thần Thức Giấc: sinh vật biển khổng lồ từ thời tạo lập thế giới, một cú quét xúc tu nhấn chìm cả tàu",
            "Bão Tố Thần Kỳ: cơn bão mang theo sét ma thuật, biến đổi người bị đánh thành sinh vật biển",
            "Thủy Tặc Đế Chế: tàu chiến của hải quân đế chế, được trang bị pháo hạng nặng và lính thiện chiến",
            "Bệnh Muối Biển: bệnh đặc trưng của thủy thủ lâu ngày trên biển, gây ảo giác và hung hãn",
            "Đá Ngầm Biến Đổi: địa hình đáy biển thay đổi không theo quy luật, bản đồ cũ có thể dẫn thẳng vào đá ngầm",
        ],
        rules=[
            "Luật của biển là luật của kẻ mạnh — nhưng truyền thống cứu vớt người đắm tàu là bất khả xâm phạm",
            "Thuyền trưởng là luật trên tàu mình — nhưng thủy thủ đoàn có quyền nổi loạn nếu thuyền trưởng dẫn họ vào chỗ chết",
            "Thông tin về tuyến đường, bão và cổ thần là thứ người ta sẵn sàng giết để có được",
            "Cờ trên tàu quan trọng hơn súng — nhầm cờ có thể khiến cả tàu bị bắn chìm",
            "Cảng tự do là đất trung lập — ai gây sự trong cảng sẽ bị tất cả các phía truy đuổi",
            "Biển không có ký ức — điều xảy ra trên biển thường không ai biết và không ai trả lời",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 5. THÀNH PHỐ BÓNG TỐI — Noir / Cyberpunk Cổ Điển
    # ═══════════════════════════════════════════════════════════
    "noir_city": WorldDefinition(
        world_id="noir_city",
        name="Thành Phố Không Ngủ",
        genre="noir / cyberpunk cổ điển",
        tone="u ám, mưa không dứt, tham nhũng ngập đến tận cổ, niềm tin là thứ xa xỉ",
        core_theme="quyền lực và sự tha hóa, liệu trong đêm tối có còn gì đáng bảo vệ không",
        world_lore=(
            "Thành phố Nexara không bao giờ ngủ và cũng không bao giờ trong sạch. "
            "Ba tập đoàn kiểm soát điện, nước, thực phẩm và an ninh — "
            "còn cảnh sát thành phố chỉ là đội bảo vệ tư nhân được gọi bằng tên khác. "
            "Dưới tầng đường là mê cung cống rãnh nơi những người không có chỗ ở sống sót, "
            "còn trên tầng thượng là sân thượng kính của tầng lớp thượng lưu không bao giờ nhìn xuống. "
            "Gần đây, một loạt vụ mất tích bí ẩn của những người có liên hệ với cả ba tập đoàn "
            "đang gợi lên nghi vấn về thứ gì đó lớn hơn đang được che đậy."
        ),
        notable_regions=[
            "Tháp Đôi Tập Đoàn (hai tòa nhà chọc trời của hai tập đoàn lớn nhất, nhìn xuống toàn thành phố như đôi mắt theo dõi)",
            "Khu Phố Đèn Đỏ (vùng giải trí và trụy lạc, kiểm soát bởi băng đảng địa phương nhưng được ba tập đoàn ngầm bảo kê)",
            "Ga Tàu Cũ (nhà ga bỏ hoang từ thập niên trước, nay là căn cứ của các nhóm kháng chiến và chợ chợ đen thông tin)",
            "Khu Dân Cư Tầng Thấp (khu nhà ổ chuột dưới mức đường, lũ lụt theo mùa, không có an ninh chính thức nhưng có luật bất thành văn riêng)",
            "Phòng Lab Bị Phong Tỏa (khu vực nghiên cứu của một tập đoàn bị phong tỏa đột ngột một tuần trước, không ai biết tại sao)",
            "Quán Bar Mưa Đêm (quán bar thông tin không chính thức, ai muốn biết chuyện gì trong thành phố đều qua đây)",
            "Tòa Án Tập Đoàn (nơi xét xử theo luật tập đoàn, không có bồi thẩm đoàn, không có kháng cáo)",
            "Mê Cung Cống Ngầm (hệ thống cống rãnh chằng chịt dưới thành phố, bản đồ chính thức đã lỗi thời 20 năm)",
        ],
        factions=[
            "Tập Đoàn Helix (kiểm soát y tế và dược phẩm, bán cả bệnh lẫn thuốc, đang nghiên cứu bí mật gì đó trong phòng lab bị phong tỏa)",
            "Tập Đoàn Kronos (kiểm soát năng lượng và giao thông, có thể cắt điện cả thành phố trong một nốt nhạc, "
            "đang muốn thâu tóm các tập đoàn còn lại)",
            "Tập Đoàn Mirage (kiểm soát truyền thông và giải trí, định hình những gì người dân biết và tin, "
            "bề ngoài thân thiện nhất nhưng nguy hiểm nhất về thông tin)",
            "Liên Minh Ngầm: mạng lưới kháng chiến phi tập trung, muốn phá vỡ sự độc quyền của ba tập đoàn, "
            "thiếu tài nguyên nhưng có đông đảo quần chúng ủng hộ bí mật",
            "Cảnh Sát Thành Phố: trên danh nghĩa độc lập nhưng thực tế chia phe theo ba tập đoàn, "
            "một số sĩ quan vẫn cố gắng làm việc đúng nghĩa nhưng áp lực cực lớn",
        ],
        danger_types=[
            "Mật Vụ Tập Đoàn: điệp viên được huấn luyện cao, ẩn náu trong mọi tầng lớp xã hội",
            "Giang Hồ Có Tổ Chức: các băng đảng đường phố được tập đoàn tài trợ ngầm, dùng để làm việc bẩn",
            "Camera Giám Sát Tự Động: hệ thống AI nhận diện khuôn mặt phủ khắp thành phố, trừ khu cống ngầm",
            "Phóng Viên Điều Tra: đôi khi người nguy hiểm nhất không phải kẻ thù mà là người muốn phanh phui sự thật",
            "Hóa Chất Trong Không Khí: chất ô nhiễm công nghiệp gây mờ nhận thức nếu tiếp xúc lâu dài không có mặt nạ",
        ],
        rules=[
            "Trong thành phố này mọi thứ đều được nghe và ghi lại — cẩn thận với những gì nói trong không gian mở",
            "Ba tập đoàn là vua — phá vỡ lợi ích của một tập đoàn sẽ bị tất cả đối xử như kẻ thù",
            "Thông tin là vũ khí mạnh nhất — ai nắm được bí mật của tập đoàn có thể sống hoặc chết vì nó",
            "Không ai làm ơn miễn phí — mọi sự giúp đỡ đều là đầu tư chờ lợi nhuận",
            "Nhân chứng không tồn tại lâu trong thành phố này nếu họ nhìn thấy điều sai trái",
            "Khu cống ngầm là vùng trung lập duy nhất — cả tập đoàn và băng đảng đều tránh vì quá phức tạp để kiểm soát",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 6. MIỀN ĐẤT LINH HỒN — Japanese Spirit / Yokai Fantasy
    # ═══════════════════════════════════════════════════════════
    "spirit_realm": WorldDefinition(
        world_id="spirit_realm",
        name="Miền Đất Linh Hồn",
        genre="japanese spirit fantasy / yokai",
        tone="yên tĩnh bề ngoài nhưng đầy nguy hiểm ẩn khuất, đẹp và chết người cùng một lúc",
        core_theme="ranh giới giữa cõi người và cõi linh, và hệ quả khi ranh giới đó mờ đi",
        world_lore=(
            "Mizushima là vùng đất nơi thế giới người và thế giới linh hồn tồn tại song song, "
            "chỉ cách nhau bởi lớp màn mỏng gọi là Tấm Lụa Trắng. "
            "Mỗi mười năm, Tấm Lụa Trắng mỏng đi trong ba ngày — gọi là Đêm Vô Ranh. "
            "Năm nay, Đêm Vô Ranh xảy ra sớm và kéo dài bất thường, "
            "các yokai tràn vào làng xóm còn một số người biến mất và được thay bằng linh hồn đội lốt. "
            "Cả triều đình thần đạo lẫn các gia tộc âm dương sư đều đang tìm hiểu nguyên nhân."
        ),
        notable_regions=[
            "Làng Sương Mù Shirakawa (ngôi làng cô lập trong thung lũng, nơi người dân đã học cách sống chung với yokai qua nhiều thế hệ)",
            "Đền Linh Thần Cổ (ngôi đền cổ nhất vùng, nơi cắm ranh giới đầu tiên giữa cõi người và cõi linh, đang suy yếu)",
            "Rừng Tre Ngàn Linh (rừng tre cổ đại nơi mỗi cây là một linh hồn bị phong ấn, ban đêm chúng nói chuyện với nhau)",
            "Chợ Đêm Ayakashi (khu chợ chỉ xuất hiện khi đêm xuống, bán cả đồ của người lẫn đồ của linh hồn, giá cả thường là ký ức hoặc năm sống)",
            "Lâu Đài Mây (pháo đài trên đỉnh núi nơi Hội Đồng Âm Dương Sư đóng trụ sở, hiện đang bị phong tỏa bởi sương mù bất thường)",
            "Hồ Gương Vỡ (hồ nước phản chiếu cõi linh hơn cõi người, nhìn vào lâu sẽ thấy quá khứ hoặc tương lai nhưng không phân biệt được cái nào)",
            "Cầu Vô Thường (cây cầu bắc qua suối ranh giới, chỉ có âm dương sư được phép đi nhưng gần đây ai cũng có thể bước qua)",
            "Thị Trấn Dưới Đáy Hồ (truyền thuyết về một thị trấn bị nhấn chìm nằm dưới Hồ Gương Vỡ, một số người tuyên bố đã thăm viếng và trở về)",
        ],
        factions=[
            "Hội Đồng Âm Dương Sư: giới tinh hoa linh thuật của cõi người, chịu trách nhiệm duy trì Tấm Lụa Trắng, "
            "hiện đang tranh cãi về nguyên nhân và giải pháp cho sự cố Đêm Vô Ranh kéo dài",
            "Triều Đình Yokai Trung Lập: các yokai có lý trí và không muốn bạo loạn, cố gắng kiểm soát đồng loại hung hãn "
            "nhưng thiếu quyền lực vì Tấm Lụa Trắng suy yếu làm trật tự cũ sụp đổ",
            "Phe Phá Ranh: một nhóm bí ẩn gồm cả người lẫn yokai, tin rằng Tấm Lụa Trắng là xiềng xích và cần bị xóa bỏ hoàn toàn",
            "Gia Tộc Exorcist Fujiwara: gia tộc trừ tà lâu đời nhất, có năng lực mạnh nhưng phương pháp tàn bạo — "
            "tiêu diệt tất cả yokai không phân biệt thiện ác",
            "Linh Hồn Lạc Lối: những linh hồn chưa siêu thoát không thuộc nhóm nào, mỗi người có câu chuyện và mục đích riêng, "
            "có thể là đồng minh hoặc kẻ thù tùy cách đối xử",
        ],
        danger_types=[
            "Yokai Hung Hãn: linh hồn thú ác độc tràn qua từ cõi linh, tấn công người vô cớ",
            "Hoán Vị Linh Hồn: yokai đội lốt người, gần như không thể phân biệt bằng mắt thường",
            "Ký Ức Độc: ký ức cũ từ cõi linh bám vào người, gây nhầm lẫn về thực tại",
            "Lời Nguyền Hợp Đồng: các linh hồn có thể ràng buộc người vào hợp đồng không rõ điều khoản",
            "Vùng Thực Tại Lẫn Lộn: khu vực nơi cõi người và cõi linh chồng lên nhau hoàn toàn, không gian và thời gian không ổn định",
        ],
        rules=[
            "Tên thật có quyền năng — đừng bao giờ cho yokai biết tên thật của mình",
            "Hợp đồng với linh hồn là bất khả xâm phạm — không thể phá vỡ mà không trả giá",
            "Đồ ăn của cõi linh sẽ ràng buộc người vào cõi đó — không ăn hay uống bất cứ thứ gì được mời",
            "Nhìn thẳng vào mắt yokai là thách thức — nhìn xuống là phục tùng, cả hai đều nguy hiểm",
            "Muối và bùa vẫn có tác dụng nhưng chỉ trì hoãn, không diệt được",
            "Mặt trời mọc là lúc linh hồn yếu nhất — kế hoạch quan trọng nên thực hiện vào bình minh",
        ],
    ),

    # ═══════════════════════════════════════════════════════════
    # 7. VÙNG CỰC BẮC BĂNG GIÁ — Viking / Norse Dark Fantasy
    # ═══════════════════════════════════════════════════════════
    "frozen_north": WorldDefinition(
        world_id="frozen_north",
        name="Vùng Cực Bắc Băng Giá",
        genre="viking / norse dark fantasy",
        tone="khắc khổ, sống chết kề cạnh, vinh dự và bạo lực đan xen không thể tách rời",
        core_theme="định nghĩa của vinh dự khi tất cả đều đang chết dần, và liệu thần linh có thực sự tồn tại không",
        world_lore=(
            "Vùng đất Nifhelm là nơi mùa đông kéo dài chín tháng và băng tuyết không bao giờ tan hoàn toàn. "
            "Các bộ tộc chiến binh sống sót bằng cách săn bắt, đột kích và thờ phụng Cây Thế Giới Yggdrasil. "
            "Ba năm trước, Cây Thế Giới bắt đầu chết dần — lá vàng úa rơi không ngừng "
            "và các thần bắt đầu im lặng. Tiên tri nói về Ragnarök đang đến sớm, "
            "nhưng một số người tin đây là thử thách để chứng minh nhân loại xứng đáng tồn tại tiếp."
        ),
        notable_regions=[
            "Thành Phố Mead-Hall Đại Thụ (thành phố lớn nhất xây quanh một cây cổ thụ khổng lồ đã chết, trung tâm chính trị và tôn giáo)",
            "Vách Đá Thần Linh (vách đá nơi người xưa khắc giao ước với thần, nay các khắc chữ đang mờ dần)",
            "Rừng Sắt (rừng cây cứng như sắt, nơi các nữ chiến binh Valkyrie được cho là ẩn náu sau khi rời bỏ thần Odin)",
            "Biển Đông Băng (vùng biển đóng băng một phần, nơi các quái vật băng giá nổi lên từ đáy biển vào mùa đông)",
            "Hang Nhà Tiên Tri (hang động nơi nhà tiên tri mù ngồi và nói những điều không ai muốn nghe nhưng đều là sự thật)",
            "Chiến Trường Cũ Blódvellir (đồng bằng nơi trận đại chiến 50 năm trước diễn ra, linh hồn binh lính vẫn chiến đấu mỗi đêm)",
            "Cổng Hel (khe núi được cho là lối vào cõi chết, gần đây có âm thanh và ánh sáng bất thường phát ra)",
            "Làng Ven Biển Hvítr (ngôi làng nhỏ của ngư dân, thường xuyên bị đột kích nhưng cũng là nơi có thông tin về các tuyến đường biển)",
        ],
        factions=[
            "Hội Đồng Jarl: liên minh các thủ lĩnh bộ tộc, đang tranh cãi về việc nên chủ động chiến đấu với Ragnarök hay tìm cách tránh né",
            "Giáo Đoàn Cây Thế Giới: tu sĩ và phù thủy thờ phụng Yggdrasil, đang tuyệt vọng tìm cách cứu cây mà không tiết lộ cho dân thường biết",
            "Berserker Máu Lạnh: chiến binh điên cuồng tin rằng chết trong chiến trận là vinh dự tối cao, đang ngày càng hung hãn khi nghe tin Ragnarök",
            "Người Ngoài Vòng Pháp Luật: những kẻ bị đuổi khỏi bộ tộc vì nhiều lý do, sống sót ở vùng hoang và đôi khi có thông tin mà không ai khác có",
            "Frost Giants Trẻ Tuổi: con cháu của Frost Giant cổ đại, không hoàn toàn thù địch với người nhưng bị tất cả các phe nhìn bằng ánh mắt nghi ngờ",
        ],
        danger_types=[
            "Draugr: xác chết hồi sinh từ các mộ cổ, mạnh gấp đôi khi người sống và không cảm thấy đau",
            "Bão Tuyết Thần: cơn bão do thần gió Njörðr giận dữ gây ra, có thể kéo dài nhiều ngày và làm người ta lạc đường hoàn toàn",
            "Jörmungandr Nhỏ: rắn con của con rắn thế giới, thỉnh thoảng nổi lên từ biển băng",
            "Giao Tranh Bộ Tộc: các bộ tộc khác luôn sẵn sàng đột kích, đặc biệt khi nguồn thực phẩm cạn kiệt mùa đông",
            "Sương Mù Niflheim: sương mù từ cõi chết thỉnh thoảng tràn lên, người đi vào có thể không tìm được đường ra",
        ],
        rules=[
            "Vinh dự là tất cả — mất danh dự còn tệ hơn chết, và chết không danh dự là tệ nhất",
            "Khách được mời vào nhà được bảo vệ tuyệt đối — đây là luật thiêng liêng nhất, vi phạm bị toàn bộ tộc truy đuổi",
            "Lời thề trước thần là bất khả xâm phạm — người bội thề bị thần và người đồng loại xa lánh",
            "Mùa đông ai cũng là kẻ thù tiềm tàng khi thức ăn thiếu — nhưng cũng là khi liên minh có giá trị nhất",
            "Thần im lặng không có nghĩa là thần không tồn tại — có thể thần đang thử thách",
            "Cây Thế Giới chết là điềm tận thế thực sự — ai đó phải tìm cách cứu nó trước khi quá muộn",
        ],
    ),
}


def load_world(world_id: str) -> WorldDefinition:
    if world_id not in WORLD_REGISTRY:
        available = ", ".join(WORLD_REGISTRY.keys())
        raise ValueError(f"World không tồn tại: '{world_id}'. Các world hiện có: {available}")
    return WORLD_REGISTRY[world_id]


def list_worlds() -> list[dict]:
    return [
        {
            "world_id": w.world_id,
            "name": w.name,
            "genre": w.genre,
            "tone": w.tone,
        }
        for w in WORLD_REGISTRY.values()
    ]
