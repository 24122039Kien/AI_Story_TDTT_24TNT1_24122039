from __future__ import annotations

from dataclasses import dataclass


@dataclass
class WorldOpening:
    location: str
    current_situation_template: str
    current_tension: str
    current_objective: str
    active_threads: list[str]
    unresolved_questions: list[str]
    recent_story_beat_template: str
    recent_event_template: str
    important_fact_template: str


WORLD_OPENINGS: dict[str, WorldOpening] = {
     "dark_fantasy": WorldOpening(
        location=(
            "rìa một khu đổ nát rộng lớn từng là thành trì của một vương quốc cổ, "
            "nay chỉ còn tro bụi và những mảnh tường đen sì vì lửa thiêng. "
            "Nơi đây nằm sát vùng cấm mang tên 'Tro tàn Eldoria' – thứ vẫn âm ỉ "
            "như một vết thương chưa lành trên thế giới."
        ),
        current_situation_template=(
            "{character_name} vừa đặt chân tới {location}. "
            "Dưới chân là đất pha tro và những mảnh vỡ của kiến trúc từng nguy nga. "
            "Trên cao, bầu trời không bao giờ thực sự sáng – một thứ ánh sáng xám xịt "
            "như lọc qua tấm kính bẩn. Phía chân trời, làn khói mỏng vẫn bốc lên từ "
            "các khe nứt dưới lòng đất, nơi lửa ngầm chưa tắt. Thế giới này tên là {world_name}."
        ),
        current_tension=(
            "Không khí nặng như chì, mỗi hơi thở như nuốt phải bụi than và mùi lưu huỳnh xa xa. "
            "Những bức tượng đổ nát có khuôn mặt bị cạo nhẵn, chỉ còn lại đôi mắt trống rỗng "
            "dường như nhìn theo từng bước chân. Thỉnh thoảng, một luồng gió lạnh bất thường "
            "thổi qua, mang theo tiếng rên rỉ từ những khe vỡ – có thể chỉ là gió, "
            "hoặc không. Ở đây, sự im lặng không phải là yên bình, mà là sự chờ đợi "
            "của một thứ gì đó đã từng chứng kiến tai họa và chưa thực sự kết thúc. "
            "Những vệt tro bụi trên mặt đất đôi khi xoáy thành hình xoắn ốc không tự nhiên, "
            "và mỗi lần như vậy, bạn cảm thấy một sự giám sát vô hình từ những tòa tháp đổ nát."
        ),
        current_objective=(
            "Trước mắt, bạn cần: (1) Quan sát khu vực một cách có hệ thống – xác định những "
            "gì còn có thể sử dụng (nước, chỗ ẩn nấp, dấu vết của người sống), "
            "(2) Tìm manh mối đầu tiên về thảm họa đã xảy ra (có thể qua các bức bích họa vỡ, "
            "những dòng chữ khắc trên đá, hoặc xác chết còn sót lại), (3) Nhận diện khu vực "
            "nguy hiểm nhất cần tránh – nơi có ánh sáng đen, hoặc nơi mặt đất phát ra tiếng vo ve "
            "của ma thuật hoang dã. Đừng mạo hiểm vào những tòa tháp còn đứng vững – "
            "chúng thường là nơi trú ngụ của thứ gì đó không muốn bị quấy rầy. "
            "Mục tiêu cuối cùng: sống sót đủ lâu để hiểu bạn đang ở đâu trong thế giới suy tàn này."
        ),
        active_threads=[
            "Bước chân đầu tiên giữa vùng tàn tích của một thế giới suy tàn – "
            "bạn vừa vô tình kích hoạt một vòng tròn cảm ứng ma thuật cũ, phát ra ánh sáng "
            "xanh lục mờ nhạt dưới chân, có thể sẽ thu hút sự chú ý từ xa.",
            "Những dấu chân lạ trên lớp tro – không phải của người, cũng không phải thú thường, "
            "mà là ba móng quặp và một vệt kéo dài, chúng bỏ đi theo hướng đông bắc, "
            "nơi có tòa tháp đổ nghiêng nhất.",
            "Một vật thể nhỏ lấp lánh giữa đống đổ nát – chiếc huy chương bị gỉ sét, "
            "mặt sau khắc một cái tên và một lời nguyền ngắn bằng thứ ngôn ngữ không còn ai nhớ. "
            "Nó vẫn hơi ấm dù không có nguồn nhiệt nào gần đây.",
            "Cảm giác bị theo dõi từ phía tây nam – không có hình bóng, không có tiếng động, "
            "nhưng mỗi khi quay lưng lại, gáy bạn lại nổi da gà."
        ],
        unresolved_questions=[
            "Tai họa nào đã để lại dấu vết rõ rệt trên khu vực này? Có phải là 'Hơi thở của vực thẳm' "
            "như lời đồn của những người lang thang cuối cùng? Hay một nghi lễ hủy diệt đã phản tác dụng?",
            "Ai đang kiểm soát hoặc theo dõi vùng đổ nát này? Liệu có một tay trùm buôn bán di vật, "
            "một giáo phái điên cuồng tìm kiếm sức mạnh cổ xưa, hay một thực thể từ thế giới bên kia?",
            "Vì sao một số khu vực ở đây vẫn còn lưu giữ nhiệt độ và ánh sáng lạ thường, "
            "trong khi những nơi khác lại chết chóc hoàn toàn? Liệu có mạch nguồn ma thuật ngầm nào chưa vỡ?",
            "Có bao nhiêu người sống sót thực sự trong bán kính mười dặm quanh đây? Và họ là kẻ tuyệt vọng, "
            "thợ săn hay những kẻ mất trí?",
            "Cấu trúc không gian ở đây có bị bẻ cong không? Bởi vì những tòa tháp trông xa nhưng sau một giờ đi bộ "
            "vẫn y nguyên khoảng cách ấy."
        ],
        recent_story_beat_template=(
            "{character_name} xuất hiện tại {location}, "
            "giữa những dấu vết mục nát của một thời đại cũ. "
            "Khi bóng tối bắt đầu trườn từ các khe nứt lên, "
            "nhân vật chính khẽ đặt tay lên chuôi kiếm (hoặc vật phòng thân), "
            "mắt lướt nhanh qua bốn hướng. Một quyết định nhỏ ở thời khắc này "
            "có thể thay đổi mọi thứ."
        ),
        recent_event_template=(
            "Nhân vật chính vừa xuất hiện tại {location}. "
            "Ngay sau đó, một trận động đất nhẹ làm rơi vài mảnh đá từ tòa tháp gần nhất, "
            "và từ bên trong vọng ra một tiếng cười khô khốc, tắt lịm nhanh chóng. "
            "Mở đầu không hề yên tĩnh."
        ),
        important_fact_template=(
            "Điểm mở đầu hiện tại thuộc vùng suy tàn của {world_name}: {location}. "
            "Hãy nhớ: ở đây, những gì trông chết chóc thực ra đang ngủ; những gì trông lặng im "
            "thực ra đang quan sát. Và không có thứ gì là vô hại."
        ),
    ),
    "mythic_east": WorldOpening(
    location=(
        "một vùng ven cổ đạo uốn lượn giữa những dãy núi thấp, nơi linh khí vốn dĩ dồi dào "
        "bỗng nhiên trở nên rối loạn như dòng sông bị chặn đập. Ở phía đông là tàn tích của "
        "một trạm dịch cũ – cửa gỗ mục nát, sân đầy cỏ dại và những mảnh giấy bùa đã phai màu. "
        "Phía tây, xa xa, khói hương từ một ngôi miếu nhỏ vẫn bay lên, nhưng không có tiếng chuông. "
        "Trên mặt đất, những vết nứt kỳ lạ tỏa ra ánh sáng nhạt như ngọc bích lẫn với sương mù."
    ),
    current_situation_template=(
        "{character_name} vừa đến {location}. Không khí mang cảm giác nặng trĩu như có "
        "vô số con mắt vô hình đang nhìn từ những tảng đá, từ những cành cây khẳng khiu. "
        "Linh khí trong thế giới {world_name} vốn tuần hoàn theo quy luật trời đất, "
        "nhưng ở đây, nó xoáy loạn như một cơn lốc thu nhỏ, hút bụi và lá khô bay ngược chiều gió. "
        "Đôi khi bạn nghe thấy tiếng khóc hoặc tiếng cười từ rất xa, nhưng không thể xác định hướng."
    ),
    current_tension=(
        "Linh khí quanh khu vực này không ổn định – nó như một tấm lưới đang rung động, "
        "khiến tóc bạn dựng ngược, làn da lạnh bất thường dù trời không quá lạnh. "
        "Cảm giác 'nhân quả' treo lơ lửng: dường như có điều gì đó đã bị gián đoạn, "
        "một lời thề chưa hoàn thành, một nghi thức dang dở. "
        "Những tảng đá ven đường xếp thành vòng tròn không tự nhiên, và bên trong mỗi vòng tròn "
        "là một chiếc chuông đồng vỡ, hoặc một mảnh vải đỏ thẫm. Có thứ gì đó đang cố giao tiếp, "
        "hoặc đang cảnh báo. Mỗi bước chân của bạn vang lên như tiếng rơi vào khoảng không, "
        "và thỉnh thoảng, bóng của bạn dài hơn bình thường, hướng về phía mặt trời – điều không thể xảy ra."
    ),
    current_objective=(
        "Bạn cần: (1) Dò xét dấu vết linh khí rối loạn – tìm nơi nào linh khí đặc quánh, "
        "nơi nào trống rỗng; (2) Xác định thế lực hoặc bí mật đang ảnh hưởng khu vực này: "
        "có thể là một yêu quái trốn thoát, một trận chiến giữa đạo sĩ và tà tu, hoặc một "
        "cấm địa bị xâm phạm; (3) Tránh bị cuốn vào nguy cơ quá sớm – không đọc những dòng chữ "
        "khắc trên đá nếu bạn chưa hiểu, không bước qua vòng tròn chuông đồng, không gọi tên "
        "bất kỳ thứ gì hiện ra trong sương mù. Trước tiên, hãy tìm một nơi an toàn để quan sát, "
        "lý tưởng là trên một gò đất cao hoặc trong miếu thờ nếu nó không bị ô uế."
    ),
    active_threads=[
        "Dòng chữ khắc trên tấm bia đá gần trạm dịch: Thiên cơ đã đoạn, nhân quả chưa mòn. ",
        'Ai đọc được những dòng này sẽ thấy mặt mình trong quá khứ. – và khi bạn nhìn vào tấm bia, '
        "mặt nước đọng dưới chân nó phản chiếu không phải khuôn mặt hiện tại của bạn.",
        "Một chiếc lông hạc trắng rơi giữa đường – nhưng lông hạc thì không thể rơi ở đây, "
        "vì hạc không còn xuất hiện từ trăm năm trước. Chiếc lông ấm, và khi bạn cầm lên, "
        "nó thì thầm một cái tên.",
        "Tiếng chuông miếu vọng ra ba tiếng, rồi im bặt – không ai đánh chuông, nhưng cánh cửa miếu "
        "khẽ mở ra một khe, đủ để thấy một bóng đen ngồi xổm trên bàn thờ, quay lưng về phía cửa.",
        "Những vòng tròn đá ven đường bắt đầu phát sáng khi bạn bước ngang – từng vòng một, "
        "theo thứ tự, như một chiếc đồng hồ điểm giờ. Vòng cuối cùng phát ra mùi máu tanh."
    ],
    unresolved_questions=[
        "Điều gì đã làm linh khí nơi này trở nên rối loạn? Có phải do một trận chiến giữa hai "
        "cường giả mà cả hai đều chết? Hay do một bảo vật bị đánh cắp khỏi phong ấn?",
        "Khu vực này có liên hệ với tông môn, triều đình hay tà đạo nào không? Từ những mảnh giấy bùa "
        "sót lại, có hai loại phù văn khác nhau – một chính thống, một bị bôi đen.",
        "Vì sao miếu thờ vẫn có khói hương dù không có người trông coi? Ai đang dâng hương, "
        "và dâng cho ai?",
        "Những vòng tròn chuông đồng là của pháp sư hay của yêu quái? Chúng đánh dấu ranh giới bảo vệ "
        "hay bẫy nhốt?",
        "Có một 'nhân quả' treo lơ lửng ở đây – vậy ai là người có nghiệp chưa dứt? Có phải bạn, "
        "kẻ vừa vô tình bước vào vùng đất này?"
    ],
    recent_story_beat_template=(
        "{character_name} bước vào {location}, nơi linh khí dao động bất thường như báo trước "
        "một chuỗi biến cố. Vừa dừng chân, một luồng gió lạnh từ lòng đất thổi lên, "
        "cuốn theo những mảnh giấy bùa chưa cháy hết. Một trong số đó dính vào ống quần bạn, "
        "và dù bạn có phủi thế nào, nó vẫn dính chặt, như một lời nhắn không lời."
    ),
    recent_event_template=(
        "Nhân vật chính vừa xuất hiện tại {location}. Ngay lập tức, ba vòng tròn đá gần nhất "
        "phát ra ánh sáng lam, và từ trong miếu đổ vọng ra tiếng chuông thứ tư – nhưng miếu chỉ có ba chuông. "
        "Một cánh cửa vô hình mở ra giữa không trung, và một bóng dáng khoác áo xám bước ra, "
        "nhìn thẳng về phía bạn, rồi tan biến."
    ),
    important_fact_template=(
        "Điểm mở đầu hiện tại thuộc {world_name}: {location}, nơi có dấu hiệu linh khí rối loạn. "
        "Hãy nhớ: trong thế giới này, mỗi hành động đều tạo thành quả báo. Ở đây, nhân quả đang bị "
        "bẻ cong, nên một lời nói suông cũng có thể trở thành lời nguyền, và một bước chân sai cũng "
        "có thể đánh thức thứ không nên đánh thức. Tốt nhất, hãy giữ tâm tĩnh và đừng tham."
    ),
),
    "dark_sea": WorldOpening(
    location=(
        "một bến cập tạm lụp xụp, nơi những tấm ván gỗ mục nát được đóng đinh vội vàng "
        "thành cầu cảng không vững chắc. Bến nằm nép mình giữa hai mỏm đá nhọn hoắt, "
        "che chở một phần trước gió nhưng không thể che giấu tiếng rì rào đe dọa từ vùng nước "
        "bất ổn phía trước. Những chiếc thuyền đánh cá cũ kỹ buộc lỏng lẻo, vỏ đầy vết hà. "
        "Trên bờ, một vài túp lều gỗ và lều vải dựng tạm, xung quanh vương vãi dây thừng, "
        "lưới rách, và những chiếc chai thủy tinh tối màu đựng thứ chất lỏng không rõ. "
        "Phía xa, màn sương xám xịt bao phủ mặt biển – nơi được gọi là 'vùng nước bất ổn', "
        "nơi mà người đi biển già dặn nhất cũng không dám vào sau khi mặt trời lặn."
    ),
    current_situation_template=(
        "{character_name} vừa tới {location}. Mùi muối, gỗ ẩm, dầu hôi và một thứ mùi tanh "
        "không phải của cá trộn lẫn trong không khí. Mặt biển trước mắt không xanh mà có màu "
        "chì pha xám, những con sóng lăn tăn nhưng bất thường – chúng đập vào mỏm đá theo "
        "một nhịp điệu sai lệch, khi nhanh khi chậm, như thể có bàn tay vô hình đang điều khiển. "
        "Thế giới này tên là {world_name}, và ở nơi ranh giới giữa đất liền và vùng nước khó lường, "
        "mọi thứ đều có giá của nó."
    ),
    current_tension=(
        "Mặt nước và con người quanh đây đều khó đoán. Trên bến, ánh mắt của những gã lái thuyền "
        "và những kẻ lang thang lướt qua bạn như đo giày – họ đang tính toán bạn có giá trị gì, "
        "hoặc bạn là mối đe dọa nào. Một số người ngồi im, mặt lạnh tanh; số khác khẽ thì thầm, "
        "ngón tay chỉ về phía biển. Dưới nước, thỉnh thoảng có bọt khí nổi lên từ độ sâu không rõ, "
        "và khi bọt vỡ, tỏa ra mùi lưu huỳnh hoặc mùi hoa nhài – một điều không bao giờ xảy ra trên biển. "
        "Một con tàu xa xa đang thả neo, nhưng không có bóng người trên boong, chỉ có những chiếc đèn lồng "
        "treo lủng lẳng, lung lay theo một hướng khác với hướng gió. Cảm giác như chỉ một sai lầm nhỏ, "
        "một lời nói sai, một bước đi sai cũng đủ để kéo mọi thứ khỏi tầm kiểm soát – và nước sẽ nuốt chửng "
        "tất cả mà không để lại dấu vết."
    ),
    current_objective=(
        "Bạn cần: (1) Đánh giá khu vực cập bến – xác định ai là người có quyền lực nhất ở đây "
        "(thường là chủ bến, hoặc tên thuyền trưởng hung dữ nhất), ai là kẻ buôn tin tức, "
        "và ai chỉ là những kẻ vô hại. (2) Tìm đầu mối về hải trình: tấm bản đồ rách treo trong quán rượu tạm, "
        "những vết khắc trên cọc buộc thuyền, hoặc một lời thì thầm từ gã say rượu. (3) Thu thập tin tức "
        "gần nhất về vùng nước bất ổn: có sinh vật gì mới xuất hiện? Có con tàu nào mất tích? "
        "Có thù lao cho việc dẫn tàu qua vùng nguy hiểm không? (4) Xác định mối nguy gần nhất trước khi tiến xa hơn "
        "– có thể là một băng cướp biển cải trang, một cơn bão ma thuật, hoặc một thứ dưới đáy nước đang đói. "
        "Đừng tin vào vẻ ngoài của bất kỳ ai; ở bến tạm này, nụ cười có thể che giấu một lưỡi dao."
    ),
    active_threads=[
        "Một chiếc chai thủy tinh trôi dạt vào cầu cảng ngay khi bạn bước xuống. Bên trong không có giấy, "
        "mà có một sợi tóc dài màu bạc quấn quanh một chiếc răng cá mập. Khi bạn cầm lên, sợi tóc tự bốc cháy, "
        "và trong khoảnh khắc, bạn thấy một khuôn mặt dưới nước đang mỉm cười với bạn.",
        "Một gã đàn ông chống gậy, mất một chân, ngồi ở góc bến liên tục lẩm bẩm: 'Nước dâng lúc nửa đêm, "
        "nước rút lúc bình minh, ai xuống tàu sau canh ba sẽ không bao giờ thấy bờ.' – và khi bạn hỏi thêm, "
        "gã chỉ tay về phía con tàu không người, cười hở lợi đen.",
        "Trên tấm ván lớn cạnh quán rượu tạm, có một thông báo viết bằng máu khô: 'Thuyền trưởng Morven cần "
        "người cho chuyến đi vào vùng nước bất ổn. Thù lao: một trăm vàng và quyền giữ lại bất cứ thứ gì "
        "tìm thấy. Điều kiện: không hỏi về hàng hóa.' Bên dưới có ba cái tên đã bị gạch bỏ.",
        "Khi bạn đứng gần mép nước, một bàn tay ướt sũng bất ngờ nắm lấy mắt cá chân bạn, "
        "rồi thả ra ngay. Dưới mặt nước, một đôi mắt to tròn màu xanh lá nhìn lên, sau đó lặn mất."
    ],
    unresolved_questions=[
        "Ai đang kiểm soát hoặc theo dõi vùng nước này? Có phải là một thủy tộc bị lãng quên? "
        "Hay một thương nhân giàu có đang thao túng thông tin về vùng nguy hiểm để độc quyền tuyến đường?",
        "Có tuyến đường, con tàu hay tin tức nào đáng chú ý gần đây không? Người ta đồn rằng ba ngày trước, "
        "một con tàu chở đầy ngọc trai đen đã biến mất không dấu vết, nhưng đêm qua, thủy thủ trên bến "
        "nghe thấy tiếng hát từ phía biển – giọng hát của thuyền trưởng con tàu đó.",
        "Vì sao vùng nước này được gọi là 'bất ổn'? Là do dòng hải lưu thất thường, quái vật biển, "
        "hay do một lời nguyền từ một nền văn minh chìm?",
        "Con tàu không người đang thả neo kia – nó đến từ đâu? Tại sao không ai dám lên đó dù nó trông còn khá mới?",
        "Có một thỏa thuận ngầm giữa những người ở bến tạm này: không ai hỏi ai đến từ đâu, "
        "và không ai ngủ hai đêm liên tiếp trên bờ. Vậy ai là người đặt ra luật đó?"
    ],
    recent_story_beat_template=(
        "{character_name} đặt chân tới {location}, nơi biển và con người đều mang vẻ bất ổn. "
        "Vừa bước xuống cầu cảng, một cơn sóng bất thường quất vào mạn thuyền gần nhất, "
        "làm rơi một chiếc hộp gỗ nhỏ xuống nước. Chiếc hộp không chìm, và từ khe hở, "
        "một thứ ánh sáng xanh lục lóe lên rồi tắt. Mọi ánh mắt trên bến đều đổ dồn về phía bạn, "
        "chờ đợi bạn làm gì tiếp theo."
    ),
    recent_event_template=(
        "Nhân vật chính vừa xuất hiện tại {location}. Cùng lúc đó, chiếc chuông trên cột buồm "
        "của con tàu không người bỗng tự động reo lên ba tiếng. Trên bến, một người phụ nữ già "
        "hét toáng lên: 'Nó đã chọn người!' rồi lăn ra ngất. Những người khác lùi lại, để lại "
        "một khoảng trống quanh bạn. Một khởi đầu không thể nào yên ả hơn được."
    ),
    important_fact_template=(
        "Điểm mở đầu hiện tại trong {world_name} là {location}, sát một vùng nước khó lường. "
        "Hãy nhớ: ở đây, đại dương không phải là kẻ thù cũng không phải bạn – nó là một thực thể "
        "có ý chí riêng. Đừng bao giờ quay lưng lại với nó khi màn đêm buông xuống. "
        "Và nếu bạn nghe thấy tiếng ai đó gọi tên mình từ phía biển, đừng trả lời. "
        "Bất kể giọng nói đó có thân thuộc đến đâu."
    ),
),
    "noir_city": WorldOpening(
    location=(
        "một góc khu phố ẩm mưa nằm chính xác trên ranh giới giữa ba vùng kiểm soát khác nhau: "
        "phía đông là lãnh địa của cảnh sát trưởng Corrigan – những chiếc đèn đường còn sáng nhưng "
        "không ai dám ra đường sau 10 giờ; phía tây là khu ổ chuột do băng Red Hook cai trị – "
        "những tòa nhà đổ nát, cửa sổ bịt ván; phía bắc là khu thương mại đen của mafia – "
        "những câu lạc bộ đêm với ánh đèn neon xanh đỏ lập lòe xuyên qua màn mưa. "
        "Góc phố này, nơi bạn đang đứng, là vùng đất không ai dám nhận – nó thuộc về 'bất kỳ ai đủ liều'."
    ),
    current_situation_template=(
        "{character_name} vừa xuất hiện tại {location}, một điểm tối và khó đoán trong {world_name}. "
        "Mưa lất phất nhưng đủ để làm ướt áo và làm mờ những vệt máu loang trên vỉa hè – "
        "có thể của người, có thể của thứ gì khác. Những cột đèn đường nhấp nháy không đều, "
        "tạo ra những mảng sáng tối chập chờn. Từ một con hẻm tối gần đó, tiếng đàn saxophone vọng ra, "
        "giai điệu buồn và méo mó như chính thành phố này. Trên tường, những tờ báo cũ bị mưa làm nhòe, "
        "chỉ còn đọc được vài từ: 'BIẾN MẤT... LẠI... KHÔNG DẤU VẾT... THỨ HAI...'"
    ),
    current_tension=(
        "Ánh đèn, tiếng mưa và sự im lặng của con người quanh đây tạo cảm giác rằng mọi thứ "
        "đều đang bị quan sát hoặc che giấu. Trên tầng thượng của tòa nhà đối diện, "
        "một chiếc bóng đen đứng yên bất động – có thể là người, có thể là cột ống khói. "
        "Dưới mặt đất, những vũng nước phản chiếu ánh đèn neon, nhưng thỉnh thoảng bóng phản chiếu "
        "của bạn lại không khớp với chuyển động của cơ thể. Một chiếc xe cảnh sát lặng lẽ lướt qua, "
        "không bật đèn ưu tiên, không còi, nhưng cửa kính xe mở hé và bạn cảm thấy một ống kính "
        "đang hướng về phía mình. Trong không khí có mùi thuốc lá rẻ tiền, rượu gin, và một mùi hóa chất "
        "lạ – thứ mà dân trong nghề gọi là 'mùi của sự lãng quên'. Ở nơi này, một cái nhìn quá lâu, "
        "một câu hỏi sai, hoặc chỉ đơn giản là đứng ở sai chỗ cũng có thể khiến bạn biến mất khỏi thế giới này."
    ),
    current_objective=(
        "Bạn cần: (1) Xác định ai đang nắm thế chủ động trong khu vực ngay lúc này – cảnh sát, "
        "băng đảng, hay một thế lực thứ ba? Hãy quan sát những người qua đường: ai đi nhanh, ai đi chậm, "
        "ai đứng yên, ai đang nhìn ai. (2) Tìm đầu mối đầu tiên: một mẩu giấy trong cống thoát nước, "
        "một điếu thuốc còn đang cháy dở bên cạnh xác chết không ai dám lại gần, hoặc một lời thì thầm "
        "từ gái điếm đứng ở góc đường – cô ta thấy mọi thứ, nhưng cô ta chỉ nói với người biết trả giá. "
        "(3) Tránh để bản thân lộ quá sớm: đừng hỏi thẳng, đừng nhìn chằm chằm, đừng chạy trốn nếu chưa bị đuổi. "
        "Hãy làm như bạn thuộc về nơi này – dựa vào tường, mồi một điếu thuốc (dù bạn không hút), "
        "và để mắt đến mọi lối thoát. Mục tiêu cuối cùng: tồn tại đủ lâu để hiểu được luật chơi của thành phố này."
    ),
    active_threads=[
        "Một chiếc phong bì màu nâu bị nhét vội vào khe hở của thùng rác sắt. Trên đó có một cái tên – "
        "tên của bạn. Bên trong là một tấm ảnh chụp chính bạn ở chính góc phố này, nhưng bức ảnh trông "
        "cũ mèm, như thể nó được chụp từ năm ngoái – trong khi bạn chưa bao giờ đặt chân đến đây trước đây.",
        "Một người đàn ông mặc áo mưa đen đang đứng đợi trước cửa một quán bar đóng cửa. "
        "Khi bạn đi ngang, hắn nói không quay mặt: 'Corrigan muốn gặp cậu. 10 phút nữa, ở cầu thang thoát hiểm phía sau tòa án.' "
        "Rồi hắn bước đi, để lại mùi thuốc lá và một chiếc chìa khóa rơi dưới đất.",
        "Từ chiếc cống thoát nước ngay dưới chân bạn, một bàn tay gầy guộc ló ra, ném lên vỉa hè một chiếc đồng hồ quả quýt bị vỡ mặt kính. "
        "Kim đồng hồ chỉ 3:15 – nhưng bây giờ là 11:47 tối. Chiếc đồng hồ vẫn kêu tích tắc, và mỗi tiếng tích tắc như tiếng bước chân đến gần.",
        "Một cô gái mặc váy đỏ chạy vụt qua bạn, lao vào con hẻm tối. Ngay sau đó, hai gã đàn ông to lớn đuổi theo. "
        "Một trong hai gã dừng lại, nhìn bạn, rút khẩu súng lục ra khỏi áo khoác, rồi lắc đầu – như thể bảo bạn đừng can thiệp – "
        "và biến mất vào bóng tối. Từ trong hẻm, một tiếng hét ngắn, rồi im lặng."
    ],
    unresolved_questions=[
        "Ai đang kiểm soát khu vực này trong bóng tối? Có phải cảnh sát trưởng Corrigan – "
        "người nổi tiếng 'dọn dẹp' thành phố bằng cách cho người biến mất? Hay băng Red Hook – "
        "những kẻ không có luật lệ nào ngoài bạo lực? Hay một thế lực thứ ba, vô hình hơn, như tổ chức 'The Dusk' mà tin đồn nói rằng họ có mặt ở khắp nơi?",
        "Có chuyện gì vừa xảy ra khiến nơi này căng thẳng bất thường? Ba ngày trước, một luật sư nổi tiếng "
        "đã biến mất cùng với chiếc cặp đựng chứng cứ của vụ án tham nhũng lớn nhất thành phố. Đêm qua, một tay sai của băng Red Hook "
        "bị treo cổ trên cầu, trong miệng nhét một tờ tiền đô la. Tất cả đều dẫn đến góc phố này.",
        "Vì sao trong bức ảnh trong phong bì, bạn lại xuất hiện ở đây từ một năm trước, trong khi bạn chưa bao giờ đến? "
        "Có phải trí nhớ của bạn bị can thiệp? Hay có một kẻ mạo danh?",
        "Chiếc đồng hồ vỡ từ cống thoát nước – nó là lời cảnh báo hay một điểm hẹn? Và tại sao nó vẫn kêu dù mặt kính đã vỡ và kim bị gãy?",
        "Có bao nhiêu người đang theo dõi bạn ngay lúc này? Và liệu có ai trong số họ muốn bảo vệ bạn, hay tất cả đều muốn bạn chết?"
    ],
    recent_story_beat_template=(
        "{character_name} xuất hiện tại {location}, nơi mưa và ánh đèn khiến mọi thứ càng khó nhìn rõ. "
        "Vừa dừng chân dưới mái hiên để tránh mưa, một viên đạn xuyên qua ô kính bên cạnh, cắm phập vào tường gạch. "
        "Bạn không nghe thấy tiếng súng – chỉ có tiếng kính vỡ và tiếng mưa. Ai đó đã dùng silencer. "
        "Khi bạn quay lại, không có ai ở phía sau, chỉ có một điếu thuốc vẫn đang cháy trên mặt đất."
    ),
    recent_event_template=(
        "Nhân vật chính vừa xuất hiện tại {location}. Ngay lập tức, toàn bộ đèn đường trên dãy phố này tắt phụt, "
        "chỉ còn ánh đèn neon từ câu lạc bộ đêm xa xa hắt lại. Trong bóng tối, bạn nghe thấy tiếng bước chân "
        "từ bốn hướng, rồi một giọng nói khàn khàn vọng ra từ loa phóng thanh của xe cảnh sát đỗ ở cuối phố: "
        "'Đừng cử động. Chúng tôi chỉ muốn nói chuyện.' Một khởi đầu không thể 'nhẹ nhàng' hơn ở thành phố này."
    ),
    important_fact_template=(
        "Điểm mở đầu hiện tại trong {world_name} là {location}, một khu vực nhạy cảm về quyền lực và thông tin. "
        "Hãy nhớ: trong thành phố này, không ai là người tốt. Cảnh sát cũng tham nhũng như băng đảng, "
        "và người vô tội là người không biết đủ. Đừng tin vào bất kỳ lời hứa nào. Đừng bao giờ quay lưng với cửa ra vào. "
        "Và quan trọng nhất: nếu bạn thấy bóng của mình không theo kịp mình, hãy chạy – chạy thật nhanh."
    ),
),
    "spirit_realm": WorldOpening(
    location=(
        "một vùng ranh giới mờ giữa làng người và dấu vết linh giới. Phía trước là một ngôi làng nhỏ "
        "với mái ngói đỏ, những hàng cau và bụi tre, khói bếp vẫn bay lên từ vài nóc nhà – "
        "nhưng không có tiếng chó sủa, không có tiếng trẻ con khóc. Phía sau là một cánh rừng già "
        "mà trong đó, giữa những thân cây cổ thụ, những dải lụa trắng và đỏ vắt ngang, "
        "và thỉnh thoảng có những chiếc đèn lồng giấy phát sáng lơ lửng không cần dây treo. "
        "Ở chính giữa, nơi bạn đang đứng, một cánh đồng lúa chín vàng trải dài, "
        "nhưng những bông lúa cong xuống không phải vì gió mà vì một sức nặng vô hình. "
        "Bầu trời trong xanh, nhưng có một vầng sáng hình trăng lơ lửng ở phía đông – "
        "điều không thể vào giữa ban ngày."
    ),
    current_situation_template=(
        "{character_name} vừa tới {location}. Sự yên tĩnh đẹp đẽ nhưng che giấu một bất an "
        "không thể gọi tên trong thế giới {world_name}. Cảnh vật ở đây đẹp như một bức tranh thủy mặc – "
        "nhưng bức tranh ấy hơi quá hoàn hảo. Những bông hoa dại ven đường nở rực rỡ, "
        "nhưng khi bạn đến gần, chúng không có mùi hương. Mặt trời chiếu sáng ấm áp, "
        "nhưng bóng của bạn lại đổ sang hướng khác với hướng của ánh sáng. "
        "Và dưới chân, cỏ mềm như nhung, nhưng khi bạn giẫm lên, không có tiếng động – "
        "không tiếng cỏ gãy, không tiếng đất lún, như thể bạn đang bước trên một tấm kính vô hình. "
        "Từ phía làng, thỉnh thoảng vọng ra tiếng chày giã gạo, tiếng cười nói xa xăm, "
        "nhưng tất cả đều như được phát ra từ một chiếc máy cũ, âm thanh bị bóp méo và trễ nửa nhịp."
    ),
    current_tension=(
        "Không khí nơi này quá tĩnh lặng theo cách không tự nhiên, như thể cõi người và cõi linh "
        "đang chồng lên nhau mà chưa ai biết hậu quả sẽ nghiêng về đâu. Đôi khi bạn nhìn thấy "
        "một bóng người lướt qua ở khóe mắt, nhưng khi quay lại, chẳng có ai. Có lúc bạn nghe thấy "
        "tiếng thì thầm sau lưng, nhưng lời nói thì không thể nhận ra – giống như ai đó đang nói chuyện "
        "bằng thứ ngôn ngữ chỉ có người chết mới hiểu. Những chiếc đèn lồng trong rừng cứ lập lòe, "
        "và mỗi lần chúng sáng lên, bạn thấy những khuôn mặt trắng bệch, không có mắt, không có miệng, "
        "lướt qua giữa các thân cây. Trên mặt đất, những bông hoa cúc vàng bỗng nhiên mọc thành vòng tròn "
        "quanh chân bạn – dân gian gọi đó là 'vòng hoa tử khí', dấu hiệu của một linh hồn đang chọn người. "
        "Bạn có thể rời đi bất cứ lúc nào, nhưng cánh đồng lúa dường như rộng hơn mỗi lần bạn quay lại nhìn."
    ),
    current_objective=(
        "Bạn cần: (1) Quan sát dấu hiệu bất thường – phân biệt đâu là thực, đâu là ảo. "
        "Hãy nhìn vào mặt nước nếu có ao hồ; cõi linh không thể phản chiếu đúng khuôn mặt người sống. "
        "Hoặc cắn nhẹ vào đầu lưỡi; nếu bạn cảm thấy đau thực sự, bạn vẫn còn ở cõi người. "
        "(2) Nhận diện điều gì thuộc về người và điều gì thuộc về linh giới: ngôi làng có thể là làng thật "
        "đang bị linh giới xâm lấn, hoặc là làng ma được tạo ra để dụ dỗ. Hãy tìm những vật bằng sắt "
        "– sắt là kẻ thù của linh hồn; nếu thấy một chiếc đinh sắt rỉ sét trên đường, hãy nhặt lên, "
        "nó sẽ bảo vệ bạn. (3) Tránh sai lầm đầu tiên: tuyệt đối không nhận bất kỳ thức ăn hay nước uống nào "
        "từ bất kỳ ai ở đây. Không bước qua vòng tròn hoa cúc. Không gọi tên bất kỳ ai trong làng nếu bạn chưa "
        "chắc họ còn sống. Và quan trọng nhất: đừng khóc, đừng sợ hãi – linh giới nuôi dưỡng bằng cảm xúc của người sống."
    ),
    active_threads=[
        "Một cụ già ngồi dưới gốc đa đầu làng, mắt nhắm nghiền, miệng mấp máy không thành lời. "
        "Trước mặt cụ là một bàn cờ tướng bằng đá, nhưng các quân cờ đang tự di chuyển. "
        "Khi bạn đến gần, cụ mở mắt – đôi mắt hoàn toàn trắng dã – và nói: 'Đã lâu lắm rồi, "
        "con cháu không về thăm nhà. Ngồi xuống, chơi một ván cờ với ông.' Trên bàn cờ, "
        "hàng tốt của bên đỏ đã bị ăn mất một con, và con tốt ấy đang nằm trên lòng bàn tay bạn, dù bạn chưa hề chạm vào.",
        "Bên bờ ao nhỏ cạnh làng, một cô gái mặc áo bà ba đang ngồi chải tóc. Mái tóc dài đến tận eo, "
        "đen óng, và khi cô chải, từng sợi tóc rụng xuống biến thành những con đom đóm nhỏ, bay lên trời rồi tắt. "
        "Cô ngước nhìn bạn, mỉm cười – và dưới bóng nước, khuôn mặt cô không có xương hàm, miệng cô kéo dài đến tận mang tai.",
        "Một đám tang đang đi qua cánh đồng. Áo quan màu trắng, không có người khiêng mà tự trôi trên không. "
        "Phía sau là hàng dài người mặc đồ tang, mặt cúi gằm. Khi đoàn tang đi ngang bạn, một người trong số họ ngẩng lên – "
        "và bạn thấy khuôn mặt của chính mình, nhưng già hơn ba mươi tuổi và đang khóc. Người đó thì thầm: 'Đừng đi theo. Chưa đến lúc.' "
        "Rồi đoàn tang biến mất sau lùm tre.",
        "Trên một tảng đá phẳng giữa rừng, có một chiếc bát hương cũ, tro nguội lạnh. Bên cạnh là ba nén hương chưa đốt. "
        "Khi bạn cầm lên, ba nén hương tự bốc cháy, khói bay thẳng lên trời không theo chiều gió. "
        "Dưới chân tảng đá, mặt đất nứt ra, lộ ra một chiếc hộp gỗ sơn son thếp vàng. Trên nắp hộp có một dòng chữ: "
        "'Người mở sẽ thấy điều mình mất, và mất điều mình thấy.'"
    ],
    unresolved_questions=[
        "Ranh giới giữa cõi người và cõi linh ở đây đã lệch đi đến mức nào? Có phải do một nghi lễ thất bại, "
        "một cơn địa chấn linh khí, hay do một linh hồn oán quá mạnh đã xé toạc màng ngăn cách?",
        "Ai hoặc thứ gì đang lợi dụng sự bất ổn của khu vực này? Một yêu quái già muốn trở lại cõi người? "
        "Một pháp sư tà đạo đang thu thập sinh khí? Hay chính cõi linh đang mở rộng lãnh thổ?",
        "Ngôi làng kia – thực sự còn người sống không? Hay tất cả đều đã chết từ lâu và chỉ đang diễn lại "
        "một ngày nào đó trong quá khứ?",
        "Tại sao đoàn tang lại mang khuôn mặt tương lai của bạn? Đó là điềm báo về cái chết của bạn, "
        "hay một lời cảnh báo để bạn rời khỏi nơi này càng sớm càng tốt?",
        "Chiếc hộp gỗ son thếp – nếu mở ra, bạn sẽ thấy điều mình đã mất. Nhưng điều bạn mất là gì? "
        "Một kỷ niệm? Một người thân? Một phần linh hồn? Liệu có đáng để đánh đổi?"
    ],
    recent_story_beat_template=(
        "{character_name} bước vào {location}, nơi cảnh vật thanh tĩnh nhưng chứa cảm giác sai lệch khó gọi tên. "
        "Vừa đặt chân lên bờ cỏ, bạn nghe thấy tiếng chuông chùa từ rất xa – ba tiếng, rồi bảy tiếng, "
        "không theo quy tắc nào. Một cánh cổng làng bằng gỗ lim đen sẫm bỗng nhiên mở toang, không có ai đẩy. "
        "Từ bên trong, một giọng nói trẻ thơ cất lên: 'Có khách đến chơi nhà!' – rồi im bặt. "
        "Bạn biết mình không nên bước vào, nhưng đôi chân cứ bước về phía cánh cổng."
    ),
    recent_event_template=(
        "Nhân vật chính vừa xuất hiện tại {location}. Ngay lập tức, tất cả những chiếc đèn lồng trong rừng "
        "bỗng nhiên tắt hết, chỉ còn lại một chiếc duy nhất ở xa xa, lập lòe màu xanh lục. "
        "Trong bóng tối, bạn nghe thấy tiếng khóc của đám trẻ con, nhưng không phải khóc thương mà là khóc cười – "
        "một thứ âm thanh rợn người. Và từ phía ngôi làng, khói bếp không còn bay lên nữa, thay vào đó là một làn sương trắng "
        "bò ra như những ngón tay, cuốn quanh chân bạn. Một khởi đầu mà bạn sẽ không quên dù có sống thêm trăm năm."
    ),
    important_fact_template=(
        "Điểm mở đầu hiện tại trong {world_name} là {location}, một vùng mang dấu hiệu giao thoa giữa hai cõi. "
        "Hãy nhớ: ở nơi ranh giới mờ nhạt, lòng người dễ bị lung lay. Đừng tham, đừng sợ, đừng yêu, đừng hận – "
        "bởi mọi cảm xúc mạnh đều là cánh cửa dẫn linh hồn bạn vào cõi linh. Nếu bạn nghe thấy tên mình được gọi từ phía rừng, "
        "hãy quay đi và bước thật nhanh về phía mặt trời. Và trên hết: chớ bao giờ quay đầu lại khi đã bước qua cánh cổng làng."
    ),
),
    "frozen_north": WorldOpening(
    location=(
        "một vùng rìa băng giáp ranh giới giữa thảo nguyên tuyết trắng và những dãy núi băng "
        "cao vời vợi, nơi được gọi là 'răng cưa của thế giới'. Phía trước là một thung lũng chết, "
        "nơi những thân cây thông cổ thụ bị đóng băng đứng im như tượng, cành cây đầy trâm băng. "
        "Phía sau là vách đá dựng đứng, trên đó có những dấu hiệu khắc của người phương bắc – "
        "hình sói, hình đại bàng, và một vòng tròn rạn nứt tượng trưng cho 'mùa đông vĩnh cửu'. "
        "Dưới chân, lớp băng dày không rõ bao nhiêu thước, nhưng thỉnh thoảng bạn nghe thấy "
        "tiếng rạn vỡ vọng lên từ sâu bên dưới – như thể có thứ gì đó đang di chuyển trong lòng băng. "
        "Xa xa, khoảng ba dặm về phía đông bắc, những làn khói mỏng manh bốc lên từ một túp lều nhỏ – "
        "dấu hiệu duy nhất của sự sống giữa mênh mông băng giá."
    ),
    current_situation_template=(
        "{character_name} vừa tới {location}. Giá lạnh và sự sống còn hiện diện rõ ràng trong "
        "thế giới {world_name}. Mỗi hơi thở đều biến thành sương trắng đặc quánh, "
        "rồi nhanh chóng đóng băng trên khăn quàng cổ. Nhiệt độ ở đây không chỉ làm tê liệt cơ thể "
        "mà còn thử thách cả lý trí – cái lạnh phương bắc có một thứ âm thanh riêng: một tiếng rít "
        "cao vút, như tiếng dao cạo trên kính, luồn qua mọi lớp áo da thú. Bầu trời trong vắt màu lam thép, "
        "nhưng không có mặt trời – chỉ có một vầng sáng mờ nhạt ở đằng đông, chiếu những bóng dài quái dị "
        "lên mặt tuyết. Và tuyết ở đây không phải màu trắng tinh khiết: nó có những vệt xanh đen, "
        "và khi bạn giẫm lên, tuyết kêu lạo xạo như tiếng xương vỡ."
    ),
    current_tension=(
        "Gió buốt, khoảng trống và dấu hiệu khắc nghiệt quanh đây khiến mỗi bước đi đều như đang "
        "thử thách cả ý chí lẫn khả năng sống sót. Những cơn gió từ phía bắc thổi xuống không liên tục – "
        "chúng im lặng trong mười phút, rồi bất ngờ ập đến như một bức tường, làm rung chuyển cả cơ thể. "
        "Khi gió ngừng, sự im lặng đến mức bạn có thể nghe thấy tiếng mạch máu chảy trong tai mình. "
        "Trên mặt tuyết, có những dấu chân kéo dài thành vệt – không phải của người, mà của một sinh vật "
        "bò sát bốn chân với ba móng vuốt, mỗi bước cách nhau gần hai mét. Những dấu chân đó dẫn thẳng về phía "
        "túp lều có khói. Bạn cũng thấy một xác chết đông lạnh dựa vào gốc cây thông – một người đàn ông mặc áo lông thú, "
        "mắt mở to, tay vẫn cầm chặt một con dao găm bằng đá. Trên ngực hắn có một vết thương sâu, "
        "nhưng không có máu – tất cả đã đông cứng từ lâu. Hắn chết cách đây ít nhất một tuần, "
        "nhưng cơ thể vẫn hồng hào, như thể chỉ vừa ngủ. Ở phương bắc này, cái lạnh bảo quản mọi thứ – "
        "kể cả nỗi đau và lời nguyền."
    ),
    current_objective=(
        "Bạn cần: (1) Tìm dấu hiệu của con người – nếu túp lều kia thực sự có người, họ có thể là cứu cánh "
        "hoặc mối nguy. Hãy quan sát từ xa: lều có cửa sổ không? Khói màu gì? Khói trắng và mảnh là dấu hiệu "
        "của lửa ấm, khói đen là của thịt nướng, còn khói xanh là của ma thuật. (2) Tìm nơi trú ẩn – nếu túp lều "
        "không an toàn, bạn cần đào hốc trên sườn núi hoặc tìm một hang động băng. Thân nhiệt của bạn sẽ không trụ "
        "quá hai giờ trong điều kiện này nếu không có nơi che chắn gió. (3) Xác định mối nguy gần nhất – dấu chân "
        "ba móng kia còn mới, sinh vật đó có thể đang ở gần. Ngoài ra, cái chết kỳ lạ của người đàn ông kia gợi ý "
        "rằng thứ giết hắn vẫn còn quanh đây. Trước khi làm bất cứ điều gì, hãy đốt một que củi khô (nếu có) – "
        "lửa xua đuổi nhiều thứ ở phương bắc, kể cả những thứ không nên tồn tại."
    ),
    active_threads=[
        "Trên một tảng đá lớn phủ đầy rêu băng, có một chiếc sừng uống rượu bằng bạc khắc hình đầu sói. "
        "Bên trong sừng còn sót lại một ít chất lỏng màu hổ phách, chưa đóng băng dù trời lạnh âm độ. "
        "Nếu bạn ngửi, bạn sẽ thấy mùi mật ong, rượu mạnh và một chút máu. Một dòng chữ rune khắc dưới đáy: "
        "'Người uống cạn sẽ thấy đường về nhà trong bão tuyết.'",
        "Xác chết đông lạnh bên gốc thông bỗng nhiên cử động – chỉ là một cơn gió mạnh làm tay hắn vung lên, "
        "nhưng con dao găm trên tay hắn rơi xuống, cắm phập vào tuyết cạnh chân bạn. Mũi dao có màu xanh đen, "
        "và xung quanh vết cắm, tuyết tan chảy thành một vòng tròn nhỏ, tỏa ra hơi ấm. Con dao này có thể "
        "giết chết sinh vật băng giá – nhưng nó cũng có thể đang gọi thứ gì đó đến.",
        "Từ phía túp lều có khói, bạn nghe thấy tiếng hát – một giọng nữ trầm ấm, hát bài ca bằng thứ ngôn ngữ cổ xưa "
        "mà bạn không hiểu. Giai điệu vừa du dương vừa ma mị, như tiếng ru của người mẹ và tiếng gọi của thần chết "
        "cùng lúc. Khi tiếng hát ngừng, một bóng người xuất hiện ở ô cửa sổ, nhìn thẳng về phía bạn, "
        "rồi kéo rèm lại.",
        "Bạn phát hiện một lối đi nhỏ dưới lớp băng – một cái hốc rộng vừa đủ một người chui qua, "
        "dẫn xuống một hang động tự nhiên. Từ bên trong, thỉnh thoảng có ánh sáng xanh lục phát ra, "
        "không phải ma thuật mà là ánh sáng sinh học từ những địa y phát quang. Nếu bạn xuống đó, "
        "bạn có thể tìm thấy nguồn nước ấm hoặc một con đường bí mật vượt qua dãy núi – "
        "nhưng cũng có thể đánh thức thứ đang ngủ say dưới lớp băng vĩnh cửu."
    ],
    unresolved_questions=[
        "Ai đang sống sót hoặc tuần tra gần khu vực này? Người phụ nữ trong túp lều – cô ta là thợ săn đơn độc, "
        "pháp sư lưu vong, hay một thực thể cải trang? Và tại sao cô ta lại hát bài ca cổ khi biết có người lạ đến?",
        "Mối đe dọa lớn nhất ở đây là con người, sinh vật, hay chính mùa đông? Có một truyền thuyết ở phương bắc: "
        "'Mùa đông không phải là thời tiết, nó là một sinh vật già nua và đói khát. Khi nó thức dậy, nó ăn thịt "
        "những kẻ yếu đuối và biến họ thành băng.' Liệu điều đó có thật không?",
        "Dấu chân ba móng kia thuộc về loài gì? Có phải là 'Băng lang' – một giống sói khổng lồ có thể đi bằng hai chân sau? "
        "Hay thứ gì cổ xưa hơn, từ thời băng hà đầu tiên?",
        "Vì sao xác chết kia vẫn hồng hào sau một tuần? Có phải hắn chết không phải vì lạnh, mà vì một thứ "
        "ma thuật đóng băng linh hồn bên trong cơ thể? Và liệu hắn có thể 'thức dậy' khi mùa xuân đến?",
        "Chiếc sừng bạc với lời hứa 'thấy đường về nhà trong bão tuyết' – nó là vật phẩm cứu mạng hay một cái bẫy? "
        "Bởi vì ở phương bắc, lời hứa của người chết thường phải trả giá bằng mạng sống."
    ],
    recent_story_beat_template=(
        "{character_name} xuất hiện tại {location}, nơi gió lạnh và khoảng không mênh mông gợi cảm giác thử thách khắc nghiệt. "
        "Vừa bước qua một mỏm đá, bạn trượt chân trên lớp băng đen, ngã sóng soài. Khi ngẩng đầu lên, "
        "bạn thấy mình đang nằm ngay cạnh một vết nứt sâu hoắm trên mặt băng, bên dưới là bóng tối "
        "và tiếng nước chảy. Một luồng hơi ấm bốc lên từ vết nứt, mang theo mùi lưu huỳnh – "
        "có suối nước nóng dưới lòng đất. Sự sống có thể tồn tại ở đây. Nhưng cũng chính vì thế, "
        "những kẻ săn mồi cũng tụ tập quanh nguồn ấm."
    ),
    recent_event_template=(
        "Nhân vật chính vừa xuất hiện tại {location}. Cùng lúc đó, một trận tuyết lở nhỏ từ sườn núi phía đông "
        "đổ xuống, không đủ lớn để vùi lấp bạn nhưng đủ để làm lộ ra một thứ: một chiếc răng nanh khổng lồ, "
        "dài bằng cánh tay người, cắm sâu vào tảng băng. Trên răng nanh có những vết khắc rune phát sáng màu đỏ máu. "
        "Và từ xa, tiếng hát trong túp lều bỗng nhiên ngừng hẳn, thay vào đó là tiếng cửa mở, rồi tiếng bước chân "
        "trên tuyết – đang tiến về phía bạn. Một khởi đầu không thể 'ấm áp' hơn ở vùng băng giá này."
    ),
    important_fact_template=(
        "Điểm mở đầu hiện tại trong {world_name} là {location}, một vùng sinh tồn khắc nghiệt của phương bắc. "
        "Hãy nhớ: Ở đây, ba điều sẽ giết bạn nhanh nhất: cái lạnh, sự cô đơn, và lòng tin sai chỗ. Đừng bao giờ "
        "cởi áo giữa bão tuyết dù bạn có ướt đến đâu. Đừng bao giờ đi theo một bóng người lạ trong đêm. "
        "Và nếu bạn thấy 'mặt trời đen' – một hiện tượng khi vầng sáng trên trời tối sầm lại giữa ban ngày – "
        "hãy quỳ xuống, che mắt, và đừng thở cho đến khi nó qua đi. Bởi vì đó không phải là nhật thực. Đó là "
        "mùa đông đang mở mắt."
    ),
),
}


def get_world_opening(world_id: str) -> WorldOpening:
    if world_id in WORLD_OPENINGS:
        return WORLD_OPENINGS[world_id]

    return WorldOpening(
        location="một khu vực xa lạ chưa được ghi nhận rõ",
        current_situation_template=(
            "{character_name} vừa xuất hiện tại {location} trong thế giới {world_name}."
        ),
        current_tension="Mọi thứ còn mơ hồ, nhưng rõ ràng khu vực này không hề an toàn.",
        current_objective="Quan sát khu vực xung quanh và tìm ra bước đi đầu tiên hợp lý.",
        active_threads=["khởi đầu ở một vùng đất xa lạ"],
        unresolved_questions=[
            "Nơi này thực sự là đâu?",
            "Điều gì đang chờ đợi ở phía trước?",
        ],
        recent_story_beat_template=(
            "{character_name} bước vào {location}, chưa rõ điều gì đang chờ phía trước."
        ),
        recent_event_template="Nhân vật chính vừa xuất hiện tại {location}.",
        important_fact_template="Điểm mở đầu hiện tại trong {world_name} là {location}.",
    )