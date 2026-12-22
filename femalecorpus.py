"""

Completed 1000 book checkpoint, going to finish going through British literature lists and do a scope of American literature lists to more accurately represent broader women's published works as they existed in English. 
Will eventually transfer names, genre information, page count, pseudonyms, and other relevant pieces of information into a CSV file to look at the statistics and spread of the dataset as it stands now.


Note: editions published after 1899 were included on a case by case basis, meaning that I individually assessed original dates of publication as well as amendations made (if any) to determine whether or not the texts were authentic to the time period. 
The only books with dates after in the colophons are books that had their copyrights renewed without any additions to the actual text. 

In addition, I would like to preface with the fact that some authors, including Confederate sympathizers, have been included not because I agree with their viewpoints, but because they serve as valuable data points. 
"""
sources = [
    "https://www.gutenberg.org/files/1342/1342-0.txt",   #Pride and Prejudice by Jane Austen
    "https://www.gutenberg.org/files/3268/3268-0.txt",   #The Mysteries of Udolpho by Ann Ward Radcliffe
    "https://www.gutenberg.org/files/21839/21839-0.txt", #Sense and Sensibility by Jane Austen
    "https://www.gutenberg.org/files/121/121-0.txt",     #Northanger Abbey by Jane Austen
    "https://www.gutenberg.org/files/158/158-0.txt",     #Emma by Jane Austen
    "https://www.gutenberg.org/files/105/105-0.txt",     #Persuasion by Jane Austen
    "https://www.gutenberg.org/files/141/141-0.txt",     #Mansfield Park by Jane Austen
    "https://www.gutenberg.org/files/145/145-0.txt",     #Middlemarch by George Eliot
    "https://www.gutenberg.org/files/550/550-0.txt",     #Silas Marner by George Eliot
    "https://www.gutenberg.org/files/507/507-0.txt",     #Adam Bede by George Eliot
    "https://www.gutenberg.org/files/6688/6688-0.txt",   #The Mill on the Floss by George Eliot
    "https://www.gutenberg.org/files/7469/7469-0.txt",   #Daniel Deronda by George Eliot
    "https://www.gutenberg.org/files/24020/24020-0.txt", #Romola by George Eliot
    "https://www.gutenberg.org/files/969/969-0.txt",     #The Tenant of Wildfell Hall by Anne Brontë
    "https://www.gutenberg.org/files/767/767-0.txt",     #Agnes Grey by Anne Brontë
    "https://www.gutenberg.org/files/1028/1028-0.txt",   #The Professor by Charlotte Brontë
    "https://www.gutenberg.org/files/30486/30486-0.txt", #Shirley by Charlotte Brontë
    "https://www.gutenberg.org/files/9182/9182-0.txt",   #Villette by Charlotte Brontë
    "https://www.gutenberg.org/files/1260/1260-0.txt",   #Jane Eyre: An Autobiography by Charlotte Brontë
    "https://www.gutenberg.org/files/768/768-0.txt",     #Wuthering Heights by Emily Brontë
    "https://www.gutenberg.org/files/37106/37106-0.txt", #Little Women; Or, Meg, Jo, Beth, and Amy by Louisa May Alcott
    "https://www.gutenberg.org/files/28203/28203-0.txt", #Moods by Louisa May Alcott
    "https://www.gutenberg.org/files/41127/41127-0.txt", #Rose in Bloom by Louisa May Alcott
    "https://www.gutenberg.org/files/2787/2787-0.txt",   #An Old-Fashioned Girl by Louisa May Alcott
    "https://www.gutenberg.org/files/2726/2726-0.txt",   #Eight Cousins by Louisa May Alcott
    "https://www.gutenberg.org/files/2786/2786-0.txt",   #Jack and Jill by Louisa May Alcott
    "https://www.gutenberg.org/files/2788/2788-0.txt",   #Little Men: Life at Plumfield With Jo's Boys by Louisa May Alcott
    "https://www.gutenberg.org/files/3499/3499-0.txt",   #Jo's Boys by Louisa May Alcott
    "https://www.gutenberg.org/files/8677/8677-0.txt",   #Behind a Mask; or, a Woman's Power by Louisa May Alcott
    "https://www.gutenberg.org/files/3795/3795-0.txt",   #Under the Lilacs by Louisa May Alcott
    "https://www.gutenberg.org/files/8384/8384-0.txt",   #Pauline's Passion and Punishment by Louisa May Alcott
    "https://www.gutenberg.org/files/34920/34920-0.txt", #Silver Pitchers: and Independence, a Centennial Love Story by Louisa May Alcott
    "https://www.gutenberg.org/files/8694/8694-0.txt",   #The Abbot's Ghost, or Maurice Treherne's Temptation: A Christmas Story by Alcott
    "https://www.gutenberg.org/files/8188/8188-0.txt",   #The Mysterious Key and What It Opened by Louisa May Alcott
    "https://www.gutenberg.org/files/84/84-0.txt",       #Frankenstein; or, the modern prometheus by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/18247/18247-0.txt", #The Last Man by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/64329/64329-0.txt", #Falkner: A Novel by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/394/394-0.txt",     #Cranford by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/4276/4276-0.txt",   #North and South by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/2153/2153-0.txt",   #Mary Barton by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/4274/4274-0.txt",   #Wives and Daughters by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/4275/4275-0.txt",   #Ruth by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/2524/2524-0.txt",   #My Lady Ludlow by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/4537/4537-0.txt",   #Sylvia's Lovers — Complete by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/4268/4268-0.txt",   #Cousin Phillis by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/2522/2522-0.txt",   #A Dark Night's Work by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/7371/7371-0.txt",   #A Sicilian Romance by Ann Ward Radcliffe
    "https://www.gutenberg.org/files/64701/64701-0.txt", #The Romance of the Forest, interspersed with some pieces of poetry. by Radcliffe
    "https://www.gutenberg.org/files/66545/66545-0.txt", #The Heir of Mondolfo by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/31180/31180-0.txt", #Ellen Middleton—A Tale by Georgiana Fullerton
    "https://www.gutenberg.org/files/3322/3322-0.txt",   #East Lynne by Mrs. Henry Wood
    "https://www.gutenberg.org/files/15627/15627-0.txt", #Verner's Pride by Mrs. Henry Wood
    "https://www.gutenberg.org/files/34587/34587-0.txt", #Mrs. Halliburton's Troubles by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58188/58188-0.txt", #Oswald Cray: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/38832/38832-0.txt", #A Life's Secret: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/57875/57875-0.txt", #Anne Hereford: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58086/58086-0.txt", #Roland Yorke by Mrs. Henry Wood
    "https://www.gutenberg.org/files/36106/36106-0.txt", #Trevlyn Hold: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/42200/42200-0.txt", #The Shadow of Ashlydyat by Mrs. Henry Wood
    "https://www.gutenberg.org/files/9192/9192-0.txt",   #The Channings: A Story by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58582/58582-0.txt", #St. Martin's Eve: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58431/58431-0.txt", #Orville College: A Story by Mrs. Henry Wood
    "https://www.gutenberg.org/files/59144/59144-0.txt", #The Master of Greylands: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/39692/39692-0.txt", #Mildred Arkell: A Novel. Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/39377/39377-0.txt", #Mildred Arkell: A Novel. Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/39693/39693-0.txt", #Mildred Arkell: A Novel. Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/40418/40418-0.txt", #It May Be True, Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/39192/39192-0.txt", #It May Be True, Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/39193/39193-0.txt", #It May Be True, Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/38623/38623-0.txt", #The Story of Charles Strange: A Novel. Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/38624/38624-0.txt", #The Story of Charles Strange: A Novel. Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/38625/38625-0.txt", #The Story of Charles Strange: A Novel. Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58345/58345-0.txt", #Within the Maze: A Novel, Vol. 1 (of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58346/58346-0.txt", #Within the Maze: A Novel, Vol. 2 (of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58046/58046-0.txt", #The Red Court Farm: A Novel (Vol. 1 of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58047/58047-0.txt", #The Red Court Farm: A Novel (Vol. 2 of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58774/58774-0.txt", #Court Netherleigh: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58288/58288-0.txt", #Bessy Rane: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/58701/58701-0.txt", #Edina: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/files/22121/22121-0.txt", #Olive: A Novel by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/45975/45975-0.txt", #The Little Lame Prince and His Travelling Cloak by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/21767/21767-0.txt", #Agatha's Husband: A Novel by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/2351/2351-0.txt",   #John Halifax, Gentleman by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/13461/13461-0.txt", #Mistress and Maid: A Household Story by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/14708/14708-0.txt", #The Laurel Bush: An Old-Fashioned Love Story by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/files/36157/36157-0.txt", #Daisy Burns (Volume 1) by Julia Kavanagh
    "https://www.gutenberg.org/files/36158/36158-0.txt", #Daisy Burns (Volume 2) by Julia Kavanagh
    "https://www.gutenberg.org/files/36160/36160-0.txt", #Rachel Gray: A Tale Founded on Fact by Julia Kavanagh
    "https://www.gutenberg.org/files/1952/1952-0.txt",   #The Yellow Wallpaper by Charlotte Perkins Gilman
    "https://www.gutenberg.org/files/6053/6053-0.txt",   #Evelina, Or, the History of a Young Lady's Entrance into the World by Fanny Burney
    "https://www.gutenberg.org/files/40619/40619-0.txt", #Camilla; or, A Picture of Youth by Fanny Burney
    "https://www.gutenberg.org/files/171/171-0.txt",     #Charlotte Temple by Mrs. Rowson
    "https://www.gutenberg.org/files/5182/5182-0.txt",   #The Old English Baron: a Gothic Story by Clara Reeve
    "https://www.gutenberg.org/files/23810/23810-0.txt", #At Fault by Kate Chopin
    "https://www.gutenberg.org/files/6346/6346-0.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 1 by Fanny Burney
    "https://www.gutenberg.org/files/7146/7146-0.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 2 by Fanny Burney
    "https://www.gutenberg.org/files/7152/7152-0.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 3 by Fanny Burney
    "https://www.gutenberg.org/files/37437/37437-0.txt", #The Wanderer; or, Female Difficulties (Volume 1 of 5) by Fanny Burney
    "https://www.gutenberg.org/files/37438/37438-0.txt", #The Wanderer; or, Female Difficulties (Volume 2 of 5) by Fanny Burney
    "https://www.gutenberg.org/files/37439/37439-0.txt", #The Wanderer; or, Female Difficulties (Volume 3 of 5) by Fanny Burney
    "https://www.gutenberg.org/files/37440/37440-0.txt", #The Wanderer; or, Female Difficulties (Volume 4 of 5) by Fanny Burney
    "https://www.gutenberg.org/files/37441/37441-0.txt", #The Wanderer; or, Female Difficulties (Volume 5 of 5) by Fanny Burney
    "https://www.gutenberg.org/files/40882/40882-0.txt", #Felix Holt, the Radical by George Eliot
    "https://www.gutenberg.org/files/2165/2165-0.txt",   #The Lifted Veil by George Eliot
    "https://www.gutenberg.org/files/2171/2171-0.txt",   #Brother Jacob by George Eliot
    "https://www.gutenberg.org/files/10762/10762-0.txt", #Impressions of Theophrastus Such by George Eliot
    "https://www.gutenberg.org/files/2547/2547-0.txt",   #Half a Life-Time Ago by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/11371/11371-0.txt", #The Moorland Cottage by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/2549/2549-0.txt",   #The Doom of the Griffiths by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/50054/50054-0.txt", #The Female Quixote; or, The Adventures of Arabella, v. 1-2 by Charlotte Lennox
    "https://www.gutenberg.org/files/45187/45187-0.txt", #The Household of Sir Thomas More by Anne Manning
    "https://www.gutenberg.org/files/61080/61080-0.txt", #Cherry & Violet: A Tale of the Great Plague by Anne Manning
    "https://www.gutenberg.org/files/51829/51829-0.txt", #The Old Chelsea Bun-House: A Tale of the Last Century by Anne Manning
    "https://www.gutenberg.org/files/49290/49290-0.txt", #The Year Nine: A Tale of the Tyrol by Anne Manning
    "https://www.gutenberg.org/files/42296/42296-0.txt", #The Duchess of Trajetto by Anne Manning
    "https://www.gutenberg.org/files/67612/67612-0.txt", #Love in Excess; or, the Fatal Enquiry by Eliza Fowler Haywood
    "https://www.gutenberg.org/files/46346/46346-0.txt", #The History of Miss Betsy Thoughtless by Eliza Fowler Haywood
    "https://www.gutenberg.org/files/10804/10804-0.txt", #The Fortunate Foundlings by Eliza Fowler Haywood
    "https://www.gutenberg.org/files/15455/15455-0.txt", #Life's Progress Through the Passions; Or, The Adventures of Natura by Haywood
    "https://www.gutenberg.org/files/1424/1424-0.txt",   #Castle Rackrent by Maria Edgeworth
    "https://www.gutenberg.org/files/1473/1473-0.txt",   #The Absentee by Maria Edgeworth
    "https://www.gutenberg.org/files/271/271-0.txt",     #Black Beauty : The autobiography of a horse by Anna Sewell
    "https://www.gutenberg.org/files/479/479-0.txt",     #Little Lord Fauntleroy by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/25810/25810-0.txt", #In Connection with the De Willoughby Claim by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/137/137-0.txt",     #Sara Crewe; Or, What Happened at Miss Minchin's Boarding School by Burnett
    "https://www.gutenberg.org/files/35300/35300-0.txt", #Louisiana by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/15651/15651-0.txt", #His Grace of Osmonde by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/1550/1550-0.txt",   #A Lady of Quality by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/9487/9487-0.txt",   #A Fair Barbarian by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/25726/25726-0.txt", #The pretty sister of José by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/25725/25725-0.txt", #That Lass O' Lowrie's by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/25727/25727-0.txt", #Vagabondia by Frances Hodgson Burnett
    "https://www.gutenberg.org/files/1212/1212-0.txt",   #Love and Freindship [sic] by Jane Austen
    "https://www.gutenberg.org/files/2521/2521-0.txt",   #Lizzie Leigh by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/2548/2548-0.txt",   #The Poor Clare by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/files/17780/17780-0.txt", #Scenes of Clerical Life by George Eliot
    "https://www.gutenberg.org/files/30273/30273-0.txt", #Tom and Maggie Tulliver by George Eliot
    "https://www.gutenberg.org/files/74643/74643-0.txt", #The Italian, Volume 1 (of 3) : or, the confessional of the Black Penitents
    "https://www.gutenberg.org/files/74640/74640-0.txt", #The Italian, Volume 2 (of 3) : or, the confessional of the Black Penitents
    "https://www.gutenberg.org/files/66749/66749-0.txt", #The Fortunes of Perkin Warbeck: a romance by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/63337/63337-0.txt", #Valperga Volume 1 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/63338/63338-0.txt", #Valperga Volume 2 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/63339/63339-0.txt", #Valperga Volume 3 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/64555/64555-0.txt", #Lodore, Vol. 1 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/64556/64556-0.txt", #Lodore, Vol. 2 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/64557/64557-0.txt", #Lodore, Vol. 3 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/files/35638/35638-0.txt", #Leonora by Maria Edgeworth
    "https://www.gutenberg.org/files/2129/2129-0.txt",   #Murad the Unlucky, and Other Tales by Maria Edgeworth
    "https://www.gutenberg.org/files/62219/62219-0.txt", #The Day of Small Things by Anne Manning
    "https://www.gutenberg.org/files/51557/51557-0.txt", #The Colloquies of Edward Osborne, Citizen and Clothworker of London by Anne Manning
    "https://www.gutenberg.org/files/35548/35548-0.txt", #Doctor Cupid: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/files/12304/12304-0.txt", #Nancy: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/files/45178/45178-0.txt", #Red as a Rose is She: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/files/34428/34428-0.txt", #Alas! A Novel by Rhoda Broughton
    "https://www.gutenberg.org/files/18459/18459-0.txt", #Dainty's Cruel Rivals; Or, The Fatal Birthday by Mrs. Alex. McVeigh Miller
    "https://www.gutenberg.org/files/7184/7184-0.txt",   #A Heart-Song of To-day (Disturbed by Fire from the 'Unruly Member'): A Novel
    "https://www.gutenberg.org/files/23789/23789-0.txt", #Cruel as the grave by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/42283/42283-0.txt", #The San Rosario Ranch by Maud Howe Elliott
    "https://www.gutenberg.org/files/3823/3823-0.txt",   #Thelma by Marie Corelli
    "https://www.gutenberg.org/files/42332/42332-0.txt", #The Sorrows of Satan by Marie Corelli
    "https://www.gutenberg.org/files/4360/4360-0.txt",   #Vendetta: A Story of One Forgotten by Marie Corelli
    "https://www.gutenberg.org/files/4394/4394-0.txt",   #A Romance of Two Worlds: A Novel by Marie Corelli
    "https://www.gutenberg.org/files/53097/53097-0.txt", #The Murder of Delicia by Marie Corelli
    "https://www.gutenberg.org/files/5114/5114-0.txt",   #Ardath: The Story of a Dead Self by Marie Corelli
    "https://www.gutenberg.org/files/68771/68771-0.txt", #The soul of Lilith by Marie Corelli
    "https://www.gutenberg.org/files/5079/5079-0.txt",   #Ziska: The Problem of a Wicked Soul by Marie Corelli
    "https://www.gutenberg.org/files/49806/49806-0.txt", #Addie's Husband; or, Through clouds to sunshine by Mrs. Gordon Smythies
    "https://www.gutenberg.org/files/36360/36360-0.txt", #Faithful Margaret: A Novel by Mrs. J. M. Simpson
    "https://www.gutenberg.org/files/76634/76634-0.txt", #Lillian's vow : or, The mystery of Raleigh House by Mrs. E. Burke Collins
    "https://www.gutenberg.org/files/76981/76981-0.txt", #Saved from herself : or, On the edge of doom by Adelaide Stirling
    "https://www.gutenberg.org/files/26259/26259-0.txt", #Her mother's secret by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/15774/15774-0.txt", #Ishmael; Or, In the Depths by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/29866/29866-0.txt", #Hidden hand by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/76591/76591-0.txt", #The deserted wife by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/29729/29729-0.txt", #Victor's Triumph by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/16094/16094-0.txt", #For Woman's Love by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/69828/69828-0.txt", #The bride's fate by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/3792/3792-0.txt",   #Capitola the madcap by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/16039/16039-0.txt", #The Lost Lady of Lone by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/75497/75497-0.txt", #The Lady of the Isle : or, the Island Princess by Southworth
    "https://www.gutenberg.org/files/69714/69714-0.txt", #The discarded daughter; or, The children of the isle by Southworth
    "https://www.gutenberg.org/files/70811/70811-0.txt", #Gloria : A novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/36713/36713-0.txt", #The Haunted Homestead: A Novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/69809/69809-0.txt", #For whose sake? by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/68610/68610-0.txt", #Love's labor won by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/70131/70131-0.txt", #How he won her by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/24337/24337-0.txt", #Capitola's peril by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/71098/71098-0.txt", #Dorothy Harcourt's secret : Sequel to "A deed without a name" by Southworth
    "https://www.gutenberg.org/files/70476/70476-0.txt", #India : the pearl of Pearl River by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/70855/70855-0.txt", #Lilith : A novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/70776/70776-0.txt", #The curse of Clifton : or, the widowed bride by Southworth
    "https://www.gutenberg.org/files/68273/68273-0.txt", #Love's bitterest cup by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/32757/32757-0.txt", #Tried for Her Life by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/14382/14382-0.txt", #The Missing Bride by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/69675/69675-0.txt", #Allworth Abbey by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/75006/75006-0.txt", #Fair play : a novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/69972/69972-0.txt", #The changed brides by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/6376/6376-0.txt",   #Self-Raised; Or, From the Depths by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/75317/75317-0.txt", #When shadows die by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/76916/76916-0.txt", #Em's husband : A sequel to "Em" by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/77295/77295-0.txt", #Brandon Coyle's wife : a sequel to "A skeleton in the closet" by Southworth
    "https://www.gutenberg.org/files/79290/79290-0.txt", #The fatal marriage : or, Orville Deville by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/files/22047/22047-0.txt", #The Love Affairs of an Old Maid by Lilian Bell
    "https://www.gutenberg.org/files/41646/41646-0.txt", #Emmeline, the Orphan of the Castle by Charlotte Smith
    "https://www.gutenberg.org/files/2601/2601-0.txt",   #Heartsease; Or, The Brother's Wife by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5700/5700-0.txt",   #Love and Life: An Old Story in Eighteenth Century Costume by Charlotte M. Yonge
    "https://www.gutenberg.org/files/6006/6006-0.txt",   #Under the Storm by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3610/3610-0.txt",   #The Daisy Chain, or Aspirations by Charlotte M. Yonge
    "https://www.gutenberg.org/files/2505/2505-0.txt",   #The Heir of Redclyffe by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3292/3292-0.txt",   #The Clever Woman of the Family by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3048/3048-0.txt",   #The Little Duke: Richard the Fearless by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5080/5080-0.txt",   #Magnum Bonum; Or, Mother Carey's Brood by Charlotte M. Yonge
    "https://www.gutenberg.org/files/26156/26156-0.txt", #Hopes and Fears by Charlotte M. Yonge
    "https://www.gutenberg.org/files/203/203-0.txt",     #Uncle Tom's Cabin by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/12354/12354-0.txt", #Pink and White Tyranny by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/55012/55012-0.txt", #Dred: A Tale of the Great Dismal Swamp by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/47874/47874-0.txt", #My Wife and I; Or, Harry Henderson's History by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/31522/31522-0.txt", #The Pearl of Orr's Island: A Story of the Coast of Maine by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/47958/47958-0.txt", #The Minister's Wooing by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/43076/43076-0.txt", #Agnes of Sorrento by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/48603/48603-0.txt", #We and Our Neighbors; or, The Records of an Unfashionable Street by Stowe
    "https://www.gutenberg.org/files/45415/45415-0.txt", #The Chimney-Corner by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/67383/67383-0.txt", #Little Foxes by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/48190/48190-0.txt", #Poganuc People: Their Loves and Lives by Harriet Beecher Stowe
    "https://www.gutenberg.org/files/5843/5843-0.txt",   #The Young Step-Mother; Or, A Chronicle of Mistakes by Charlotte M. Yonge
    "https://www.gutenberg.org/files/6331/6331-0.txt",   #The Pillars of the House; Or, Under Wode, Under Rode, Vol. 1 (of 2) by Yonge
    "https://www.gutenberg.org/files/5124/5124-0.txt",   #Henrietta's Wish; Or, Domineering by Charlotte M. Yonge
    "https://www.gutenberg.org/files/44721/44721-0.txt", #The Pillars of the House; Or, Under Wode, Under Rode, Vol. 2 (of 2) by Yonge
    "https://www.gutenberg.org/files/5274/5274-0.txt",   #The Chaplet of Pearls by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4235/4235-0.txt",   #Dynevor Terrace; Or, The Clue of Life — Volume 1 by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3744/3744-0.txt",   #The Trial; Or, More Links of the Daisy Chain by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5708/5708-0.txt",   #Stray Pearls: Memoirs of Margaret De Ribaumont, Viscountess of Bellaise by Yonge
    "https://www.gutenberg.org/files/32200/32200-0.txt", #Sowing and Sewing: A Sexagesima Story by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5251/5251-0.txt",   #The Long Vacation by Charlotte M. Yonge
    "https://www.gutenberg.org/files/6007/6007-0.txt",   #The Two Sides of the Shield by Charlotte M. Yonge
    "https://www.gutenberg.org/files/12449/12449-0.txt", #A Reputed Changeling; Or, Three Seventh Years Two Centuries Ago by Yonge
    "https://www.gutenberg.org/files/4236/4236-0.txt",   #Dynevor Terrace; Or, The Clue of Life — Volume 2 by Charlotte M. Yonge
    "https://www.gutenberg.org/files/9959/9959-0.txt",   #The Armourer's Prentices by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4364/4364-0.txt",   #The Lances of Lynwood by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3139/3139-0.txt",   #The Dove in the Eagle's Nest by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4267/4267-0.txt",   #Abbeychurch; Or, Self-Control and Self-Conceit by Charlotte M. Yonge
    "https://www.gutenberg.org/files/2573/2573-0.txt",   #The Caged Lion by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5156/5156-0.txt",   #Beechcroft at Rockstone by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4271/4271-0.txt",   #A Modern Telemachus by Charlotte M. Yonge
    "https://www.gutenberg.org/files/5313/5313-0.txt",   #The Herd Boy and His Hermit by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4296/4296-0.txt",   #Friarswood Post Office by Charlotte M. Yonge
    "https://www.gutenberg.org/files/21223/21223-0.txt", #The Carbonels by Charlotte M. Yonge
    "https://www.gutenberg.org/files/7387/7387-0.txt",   #Grisly Grisell; Or, The Laidly Lady of Whitburn: A Tale of the Wars of the…
    "https://www.gutenberg.org/files/20323/20323-0.txt", #That Stick by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4659/4659-0.txt",   #Lady Hester; Or, Ursula's Narrative by Charlotte M. Yonge
    "https://www.gutenberg.org/files/9926/9926-0.txt",   #The Two Guardians by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4053/4053-0.txt",   #Nuttie's Father by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4944/4944-0.txt",   #Scenes and Characters, or, Eighteen Months at Beechcroft by Charlotte M. Yonge
    "https://www.gutenberg.org/files/12485/12485-0.txt", #The Three Brides by Charlotte M. Yonge
    "https://www.gutenberg.org/files/3696/3696-0.txt",   #The Prince and the Page: A Story of the Last Crusade by Charlotte M. Yonge
    "https://www.gutenberg.org/files/4347/4347-0.txt",   #My Young Alcides: A Faded Photograph by Charlotte M. Yonge
    "https://www.gutenberg.org/files/24651/24651-0.txt", #Old Times at Otterbourne by Charlotte M. Yonge
    "https://www.gutenberg.org/files/25493/25493-0.txt", #A Cathedral Courtship by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/721/721-0.txt",     #The Birds' Christmas Carol by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/18531/18531-0.txt", #Timothy's Quest by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/15630/15630-0.txt", #Polly Oliver's Problem by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/13506/13506-0.txt", #The Story of Patsy by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/28877/28877-0.txt", #Penelope's Progress by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/files/28006/28006-0.txt", #The Perpetual Curate by Mrs. Oliphant
    "https://www.gutenberg.org/files/10052/10052-0.txt", #The Open Door, and the Portrait. by Mrs. Oliphant
    "https://www.gutenberg.org/files/41286/41286-0.txt", #Miss Marjoribanks by Mrs. Oliphant
    "https://www.gutenberg.org/files/28629/28629-0.txt", #Phoebe, Junior by Mrs. Oliphant
    "https://www.gutenberg.org/files/48197/48197-0.txt", #Hester: A Story of Contemporary Life, Volume 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/48199/48199-0.txt", #Hester: A Story of Contemporary Life, Volume 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/55868/55868-0.txt", #Lady William by Mrs. Oliphant
    "https://www.gutenberg.org/files/54106/54106-0.txt", #Neighbours on the Green by Mrs. Oliphant
    "https://www.gutenberg.org/files/59918/59918-0.txt", #The Story of a Governess by Mrs. Oliphant
    "https://www.gutenberg.org/files/42045/42045-0.txt", #The Curate in Charge by Mrs. Oliphant
    "https://www.gutenberg.org/files/11521/11521-0.txt", #A Beleaguered City by Mrs. Oliphant
    "https://www.gutenberg.org/files/42013/42013-0.txt", #Salem Chapel, v. 1/2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/54108/54108-0.txt", #Squire Arden; volume 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/47619/47619-0.txt", #At His Gates: A Novel. Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/45816/45816-0.txt", #The House on the Moor, v. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/63902/63902-0.txt", #The Duke's Daughter; and, The Fugitives; vol. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/28637/28637-0.txt", #The Marriage of Elinor by Mrs. Oliphant
    "https://www.gutenberg.org/files/55122/55122-0.txt", #The Athelings; or, the Three Gifts. Complete by Mrs. Oliphant
    "https://www.gutenberg.org/files/51265/51265-0.txt", #The Last of the Mortimers: A Story in Two Voices by Mrs. Oliphant
    "https://www.gutenberg.org/files/53744/53744-0.txt", #Sir Robert's Fortune: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/files/71919/71919-0.txt", #Christian Melville by Mrs. Oliphant
    "https://www.gutenberg.org/files/53583/53583-0.txt", #Ombra by Mrs. Oliphant
    "https://www.gutenberg.org/files/55827/55827-0.txt", #Who Was Lost and Is Found: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/files/45818/45818-0.txt", #The House on the Moor, v. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/44080/44080-0.txt", #Madonna Mary by Mrs. Oliphant
    "https://www.gutenberg.org/files/47555/47555-0.txt", #The Wizard's Son, Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/54122/54122-0.txt", #Squire Arden; volume 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/55155/55155-0.txt", #Old Mr. Tredgold by Mrs. Oliphant
    "https://www.gutenberg.org/files/52575/52575-0.txt", #The Cuckoo in the Nest, v. 1/2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/47591/47591-0.txt", #The Ladies Lindores, Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/48198/48198-0.txt", #Hester: A Story of Contemporary Life, Volume 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/52060/52060-0.txt", #The Sorceress (complete) by Mrs. Oliphant
    "https://www.gutenberg.org/files/63562/63562-0.txt", #Harry Joscelyn; vol. 3 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/65329/65329-0.txt", #Mrs. Arthur; vol. 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/65153/65153-0.txt", #Within the Precincts by Mrs. Oliphant
    "https://www.gutenberg.org/files/65328/65328-0.txt", #Mrs. Arthur; vol. 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/72221/72221-0.txt", #Carità by Mrs. Oliphant
    "https://www.gutenberg.org/files/58462/58462-0.txt", #The Story of Valentine and His Brother by Mrs. Oliphant
    "https://www.gutenberg.org/files/49597/49597-0.txt", #It was a Lover and His Lass by Mrs. Oliphant
    "https://www.gutenberg.org/files/47620/47620-0.txt", #At His Gates: A Novel. Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/47557/47557-0.txt", #The Wizard's Son, Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/64540/64540-0.txt", #The Greatest Heiress in England by Mrs. Oliphant
    "https://www.gutenberg.org/files/61916/61916-0.txt", #Effie Ogilvie: the story of a young life (Complete) by Mrs. Oliphant
    "https://www.gutenberg.org/files/53182/53182-0.txt", #The Sorceress, v. 3 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/52388/52388-0.txt", #Whiteladies by Mrs. Oliphant
    "https://www.gutenberg.org/files/10050/10050-0.txt", #A Little Pilgrim: Stories of the Seen and the Unseen by Mrs. Oliphant
    "https://www.gutenberg.org/files/65226/65226-0.txt", #John, A Love Story; vol. 1 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/29890/29890-0.txt", #The Doctor's Family by Mrs. Oliphant
    "https://www.gutenberg.org/files/61954/61954-0.txt", #The Lady's Walk by Mrs. Oliphant
    "https://www.gutenberg.org/files/63142/63142-0.txt", #Harry Joscelyn; vol. 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/64778/64778-0.txt", #He that will not when he may; vol. II by Mrs. Oliphant
    "https://www.gutenberg.org/files/59055/59055-0.txt", #The Heir Presumptive and the Heir Apparent by Mrs. Oliphant
    "https://www.gutenberg.org/files/54841/54841-0.txt", #Brownlows: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/files/59759/59759-0.txt", #The Executor by Mrs. Oliphant
    "https://www.gutenberg.org/files/71671/71671-0.txt", #Innocent : a tale of modern life by Mrs. Oliphant
    "https://www.gutenberg.org/files/65631/65631-0.txt", #May; vol. I by Mrs. Oliphant
    "https://www.gutenberg.org/files/65458/65458-0.txt", #The Primrose Path: A Chapter in the Annals of the Kingdom of Fife by Mrs. Oliphant
    "https://www.gutenberg.org/files/62466/62466-0.txt", #The Prodigals and Their Inheritance; Complete by Mrs. Oliphant
    "https://www.gutenberg.org/files/52756/52756-0.txt", #The Cuckoo in the Nest, v. 2/2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/61445/61445-0.txt", #A House Divided Against Itself (Complete) by Mrs. Oliphant
    "https://www.gutenberg.org/files/58710/58710-0.txt", #The Land of Darkness by Mrs. Oliphant
    "https://www.gutenberg.org/files/53645/53645-0.txt", #Heart and Cross by Mrs. Oliphant
    "https://www.gutenberg.org/files/66376/66376-0.txt", #Young Musgrave by Mrs. Oliphant
    "https://www.gutenberg.org/files/63903/63903-0.txt", #The Duke's Daughter; and, The Fugitives; vol. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/30692/30692-0.txt", #Sir Tom by Mrs. Oliphant
    "https://www.gutenberg.org/files/47618/47618-0.txt", #At His Gates: A Novel. Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/74734/74734-0.txt", #Caleb Field : A tale of the Puritans by Mrs. Oliphant
    "https://www.gutenberg.org/files/61782/61782-0.txt", #A Poor Gentleman by Mrs. Oliphant
    "https://www.gutenberg.org/files/47592/47592-0.txt", #The Ladies Lindores, Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/55784/55784-0.txt", #Two Strangers by Mrs. Oliphant
    "https://www.gutenberg.org/files/47593/47593-0.txt", #The Ladies Lindores, Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/63158/63158-0.txt", #Harry Joscelyn; vol. 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/58707/58707-0.txt", #Kirsteen: The Story of a Scotch Family Seventy Years Ago by Mrs. Oliphant
    "https://www.gutenberg.org/files/45817/45817-0.txt", #The House on the Moor, v. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/58253/58253-0.txt", #The Minister's Wife by Mrs. Oliphant
    "https://www.gutenberg.org/files/64779/64779-0.txt", #He that will not when he may; vol. III by Mrs. Oliphant
    "https://www.gutenberg.org/files/59720/59720-0.txt", #The Son of His Father; vol. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/55166/55166-0.txt", #The Unjust Steward; or, The Minister's Debt by Mrs. Oliphant
    "https://www.gutenberg.org/files/52615/52615-0.txt", #The Two Marys by Mrs. Oliphant
    "https://www.gutenberg.org/files/65633/65633-0.txt", #May; vol. II by Mrs. Oliphant
    "https://www.gutenberg.org/files/55140/55140-0.txt", #A House in Bloomsbury by Mrs. Oliphant
    "https://www.gutenberg.org/files/63302/63302-0.txt", #Cousin Mary by Mrs. Oliphant
    "https://www.gutenberg.org/files/59721/59721-0.txt", #The Son of His Father; vol. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/59424/59424-0.txt", #The Railway Man and His Children by Mrs. Oliphant
    "https://www.gutenberg.org/files/47556/47556-0.txt", #The Wizard's Son, Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/61482/61482-0.txt", #The Mystery of Mrs. Blencarrow by Mrs. Oliphant
    "https://www.gutenberg.org/files/65227/65227-0.txt", #John, A Love Story; vol. 2 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/58323/58323-0.txt", #The Three Brothers; Complete by Mrs. Oliphant
    "https://www.gutenberg.org/files/74930/74930-0.txt", #Memoirs and resolutions of Adam Graeme of Mossgray, including some chronicles…
    "https://www.gutenberg.org/files/57988/57988-0.txt", #A son of the soil by Mrs. Oliphant
    "https://www.gutenberg.org/files/63901/63901-0.txt", #The Duke's Daughter; and, The Fugitives; vol. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/64777/64777-0.txt", #He that will not when he may; vol. I by Mrs. Oliphant
    "https://www.gutenberg.org/files/10051/10051-0.txt", #The Little Pilgrim: Further Experiences. by Mrs. Oliphant
    "https://www.gutenberg.org/files/65935/65935-0.txt", #For love and life; vol. 2 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/15410/15410-0.txt", #A Little Pilgrim in the Unseen by Mrs. Oliphant
    "https://www.gutenberg.org/files/60018/60018-0.txt", #The Son of His Father; vol. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/files/63582/63582-0.txt", #Oliver's Bride; A true Story by Mrs. Oliphant
    "https://www.gutenberg.org/files/59326/59326-0.txt", #The Quiet Heart by Mrs. Oliphant
    "https://www.gutenberg.org/files/65934/65934-0.txt", #For love and life; vol. 1 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/files/73086/73086-0.txt", #Harry Muir : A story of Scottish life, vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/72777/72777-0.txt", #Harry Muir : A story of Scottish life, vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/72715/72715-0.txt", #Harry Muir : A story of Scottish life, vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/files/78381/78381-0.txt", #An odd couple by Mrs. Oliphant
    "https://www.gutenberg.org/files/58459/58459-0.txt", #Lady Car: The Sequel of a Life by Mrs. Oliphant
    "https://www.gutenberg.org/files/58446/58446-0.txt", #Sons and Daughters by Mrs. Oliphant
    "https://www.gutenberg.org/files/29891/29891-0.txt", #The Rector by Mrs. Oliphant
    "https://www.gutenberg.org/files/24898/24898-0.txt", #Robert Elsmere by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/8076/8076-0.txt",   #The History of David Grieve by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/13728/13728-0.txt", #Marcella by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/9633/9633-0.txt",   #Sir George Tressady — Volume I by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/9634/9634-0.txt",   #Sir George Tressady — Volume II by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/9441/9441-0.txt",   #Helbeck of Bannisdale — Volume I by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/9442/9442-0.txt",   #Helbeck of Bannisdale — Volume II by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/13432/13432-0.txt", #Miss Bretherton by Mrs. Humphry Ward
    "https://www.gutenberg.org/files/287/287-0.txt",     #Remember the Alamo by Amelia E. Barr
    "https://www.gutenberg.org/files/16258/16258-0.txt", #The Squire of Sandal-Side: A Pastoral Romance by Amelia E. Barr
    "https://www.gutenberg.org/files/29909/29909-0.txt", #A Singer from the Sea by Amelia E. Barr
    "https://www.gutenberg.org/files/32144/32144-0.txt", #Jan Vedder's Wife by Amelia E. Barr
    "https://www.gutenberg.org/files/31835/31835-0.txt", #Prisoners of Conscience by Amelia E. Barr
    "https://www.gutenberg.org/files/17173/17173-0.txt", #The Bow of Orange Ribbon: A Romance of New York by Amelia E. Barr
    "https://www.gutenberg.org/files/7062/7062-0.txt",   #A Daughter of Fife by Amelia E. Barr
    "https://www.gutenberg.org/files/9374/9374-0.txt",   #A Knight of the Nets by Amelia E. Barr
    "https://www.gutenberg.org/files/6806/6806-0.txt",   #The Hallam Succession by Amelia E. Barr
    "https://www.gutenberg.org/files/33195/33195-0.txt", #Was It Right to Forgive? A Domestic Romance by Amelia E. Barr
    "https://www.gutenberg.org/files/34628/34628-0.txt", #I, Thou, and the Other One: A Love Story by Amelia E. Barr
    "https://www.gutenberg.org/files/33599/33599-0.txt", #A Rose of a Hundred Leaves: A Love Story by Amelia E. Barr
    "https://www.gutenberg.org/files/46363/46363-0.txt", #Her Dark Inheritance by Mrs. E. Burke Collins
    "https://www.gutenberg.org/files/70139/70139-0.txt", #A bitter reckoning; or, Violet Arleigh by Mrs. E. Burke Collins
    "https://www.gutenberg.org/files/53009/53009-0.txt", #Patience Sparhawk and Her Times: A Novel by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/3706/3706-0.txt",   #The Valiant Runaways by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/50169/50169-0.txt", #Hermia Suydam by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/35512/35512-0.txt", #A Daughter of the Vine by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/12833/12833-0.txt", #What Dreams May Come by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/67075/67075-0.txt", #A Whirl Asunder by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/68222/68222-0.txt", #His fortunate Grace by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/files/51103/51103-0.txt", #A Chautauqua Idyl by Grace Livingston Hill
    "https://www.gutenberg.org/files/26742/26742-0.txt", #The Chautauqua Girls At Home by Pansy
    "https://www.gutenberg.org/files/20808/20808-0.txt", #Three People by Pansy
    "https://www.gutenberg.org/files/9091/9091-0.txt",   #Ester Ried Yet Speaking by Pansy
    "https://www.gutenberg.org/files/45537/45537-0.txt", #Interrupted by Pansy
    "https://www.gutenberg.org/files/54078/54078-0.txt", #Ruth Erskine's Crosses by Pansy
    "https://www.gutenberg.org/files/9648/9648-0.txt",   #Tip Lewis and His Lamp by Pansy
    "https://www.gutenberg.org/files/12662/12662-0.txt", #Four Girls at Chautauqua by Pansy
    "https://www.gutenberg.org/files/60174/60174-0.txt", #The Children of the Abbey: A Tale by Regina Maria Roche
    "https://www.gutenberg.org/files/17886/17886-0.txt", #Jerome, A Poor Man: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/17428/17428-0.txt", #Pembroke: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/17792/17792-0.txt", #The Jamesons by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/17885/17885-0.txt", #Madelon: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/17891/17891-0.txt", #Evelina's Garden by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/17790/17790-0.txt", #Jane Field: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/files/41655/41655-0.txt", #Stephen: A Soldier of the Cross by Florence Morse Kingsley
    "https://www.gutenberg.org/files/29581/29581-0.txt", #The Bondwoman by Marah Ellis Ryan
    "https://www.gutenberg.org/files/36246/36246-0.txt", #Told in the Hills: A Novel by Marah Ellis Ryan
    "https://www.gutenberg.org/files/2374/2374-0.txt",   #Dora Thorne by Charlotte M. Brame
    "https://www.gutenberg.org/files/33989/33989-0.txt", #Love Works Wonders: A Novel by Charlotte M. Brame
    "https://www.gutenberg.org/files/31489/31489-0.txt", #A Mad Love by Charlotte M. Brame
    "https://www.gutenberg.org/files/41932/41932-0.txt", #A Fair Mystery: The Story of a Coquette by Charlotte M. Brame
    "https://www.gutenberg.org/files/12886/12886-0.txt", #The Coquette's Victim by Charlotte M. Brame
    "https://www.gutenberg.org/files/13162/13162-0.txt", #Coralie by Charlotte M. Brame
    "https://www.gutenberg.org/files/15181/15181-0.txt", #My Mother's Rival by Charlotte M. Brame
    "https://www.gutenberg.org/files/15183/15183-0.txt", #The Tragedy of the Chain Pier by Charlotte M. Brame
    "https://www.gutenberg.org/files/15182/15182-0.txt", #Marion Arleigh's Penance by Charlotte M. Brame
    "https://www.gutenberg.org/files/12669/12669-0.txt", #Marriage by Susan Ferrier
    "https://www.gutenberg.org/files/46708/46708-0.txt", #The Dead Letter: An American Romance by Metta Victoria Fuller Victor
    "https://www.gutenberg.org/files/46586/46586-0.txt", #Alice Wilde: The Raftsman's Daughter. A Forest Romance by Victor
    "https://www.gutenberg.org/files/20754/20754-0.txt", #The Blunders of a Bashful Man by Metta Victoria Fuller Victor
    "https://www.gutenberg.org/files/68363/68363-0.txt", #Nat Wolfe; or, The gold hunters: A romance of Pike's Peak and New York by Victor
    "https://www.gutenberg.org/files/1327/1327-0.txt",   #Elizabeth and Her German Garden by Elizabeth Von Arnim
    "https://www.gutenberg.org/files/5991/5991-0.txt",   #The Solitary Summer by Elizabeth Von Arnim
    "https://www.gutenberg.org/files/31879/31879-0.txt", #Coelebs In Search of a Wife by Hannah More
    "https://www.gutenberg.org/files/23106/23106-0.txt", #Helen and Arthur; or, Miss Thusa's Spinning Wheel by Caroline Lee Hentz
    "https://www.gutenberg.org/files/20462/20462-0.txt", #Ernest Linwood; or, The Inner Life of the Author by Caroline Lee Hentz
    "https://www.gutenberg.org/files/21690/21690-0.txt", #Flint: His Faults, His Friendships and His Fortunes by Maud Wilder Goodwin
    "https://www.gutenberg.org/files/54066/54066-0.txt", #The Younger Sister: A Novel, Volumes 1-3 by Mrs. Hubback
    "https://www.gutenberg.org/files/70732/70732-0.txt", #The old vicarage : A novel by Mrs. Hubback
    "https://www.gutenberg.org/files/23780/23780-0.txt", #A Little Girl in Old New York by Amanda M. Douglas
    "https://www.gutenberg.org/files/23781/23781-0.txt", #A Little Girl of Long Ago; Or, Hannah Ann by Amanda M. Douglas
    "https://www.gutenberg.org/files/28648/28648-0.txt", #A Little Girl in Old Philadelphia by Amanda M. Douglas
    "https://www.gutenberg.org/files/23786/23786-0.txt", #A Little Girl in Old Boston by Amanda M. Douglas
    "https://www.gutenberg.org/files/30436/30436-0.txt", #Hope Mills; Or, Between Friend and Sweetheart by Amanda M. Douglas
    "https://www.gutenberg.org/files/43659/43659-0.txt", #The Old Woman Who Lived in a Shoe; Or, There's No Place Like Home by Douglas
    "https://www.gutenberg.org/files/24376/24376-0.txt", #Floyd Grandon's Honor by Amanda M. Douglas
    "https://www.gutenberg.org/files/36907/36907-0.txt", #In Wild Rose Time by Amanda M. Douglas
    "https://www.gutenberg.org/files/40525/40525-0.txt", #Kathie's Soldiers by Amanda M. Douglas
    "https://www.gutenberg.org/files/71729/71729-0.txt", #Seven daughters by Amanda M. Douglas
    "https://www.gutenberg.org/files/25551/25551-0.txt", #Six Girls: A Home Story by Fannie Belle Irving
    "https://www.gutenberg.org/files/134/134-0.txt",     #Maria; Or, The Wrongs of Woman by Mary Wollstonecraft
    "https://www.gutenberg.org/files/16357/16357-0.txt", #Mary: A Fiction by Mary Wollstonecraft
    "https://www.gutenberg.org/files/37355/37355-0.txt", #Pray You, Sir, Whose Daughter? by Helen H. Gardener
    "https://www.gutenberg.org/files/42328/42328-0.txt", #An Unofficial Patriot by Helen H. Gardener
    "https://www.gutenberg.org/files/25481/25481-0.txt", #Little Grandfather by Sophie May
    "https://www.gutenberg.org/files/23540/23540-0.txt", #The Twin Cousins by Sophie May
    "https://www.gutenberg.org/files/25507/25507-0.txt", #Little Grandmother by Sophie May
    "https://www.gutenberg.org/files/25356/25356-0.txt", #Aunt Madge's Story by Sophie May
    "https://www.gutenberg.org/files/25484/25484-0.txt", #Captain Horace by Sophie May
    "https://www.gutenberg.org/files/20984/20984-0.txt", #Prudy Keeping House by Sophie May
    "https://www.gutenberg.org/files/24711/24711-0.txt", #Little Prudy by Sophie May
    "https://www.gutenberg.org/files/48648/48648-0.txt", #Doctor Papa by Sophie May
    "https://www.gutenberg.org/files/20699/20699-0.txt", #Dotty Dimple at Her Grandmother's by Sophie May
    "https://www.gutenberg.org/files/11257/11257-0.txt", #Little Folks Astray by Sophie May
    "https://www.gutenberg.org/files/19247/19247-0.txt", #Dotty Dimple's Flyaway by Sophie May
    "https://www.gutenberg.org/files/48951/48951-0.txt", #Dotty Dimple at School by Sophie May
    "https://www.gutenberg.org/files/25396/25396-0.txt", #Dotty Dimple At Home by Sophie May
    "https://www.gutenberg.org/files/49227/49227-0.txt", #Kittyleen by Sophie May
    "https://www.gutenberg.org/files/14202/14202-0.txt", #Little Prudy's Sister Susy by Sophie May
    "https://www.gutenberg.org/files/49519/49519-0.txt", #Jimmy Boy by Sophie May
    "https://www.gutenberg.org/files/16390/16390-0.txt", #Little Prudy's Dotty Dimple by Sophie May
    "https://www.gutenberg.org/files/48862/48862-0.txt", #Little Pitchers by Sophie May
    "https://www.gutenberg.org/files/49186/49186-0.txt", #Flaxie Growing Up by Sophie May
    "https://www.gutenberg.org/files/16383/16383-0.txt", #Dotty Dimple Out West by Sophie May
    "https://www.gutenberg.org/files/49686/49686-0.txt", #Little Prudy's Cousin Grace by Sophie May
    "https://www.gutenberg.org/files/10320/10320-0.txt", #Dotty Dimple at Play by Sophie May
    "https://www.gutenberg.org/files/367/367-0.txt",     #The Country of the Pointed Firs by Sarah Orne Jewett
    "https://www.gutenberg.org/files/27923/27923-0.txt", #Betty Leicester: A Story For Girls by Sarah Orne Jewett
    "https://www.gutenberg.org/files/41831/41831-0.txt", #Betty Leicester's Christmas by Sarah Orne Jewett
    "https://www.gutenberg.org/files/23795/23795-0.txt", #Katie Robertson : A girls story of factory life by Margaret E. Winslow
    "https://www.gutenberg.org/files/335/335-0.txt",     #Frances Waldeaux: A Novel by Rebecca Harding Davis
    "https://www.gutenberg.org/files/515/515-0.txt",     #Margret Howth: A Story of To-day by Rebecca Harding Davis
    "https://www.gutenberg.org/files/27811/27811-0.txt", #Macaria by Augusta J. Evans
    "https://www.gutenberg.org/files/4209/4209-0.txt",   #At the Mercy of Tiberius by Augusta J. Evans
    "https://www.gutenberg.org/files/31620/31620-0.txt", #Vashti; Or, Until Death Us Do Part by Augusta J. Evans
    "https://www.gutenberg.org/files/4553/4553-0.txt",   #St. Elmo by Augusta J. Evans
    "https://www.gutenberg.org/files/4246/4246-0.txt",   #Beulah by Augusta J. Evans
    "https://www.gutenberg.org/files/15470/15470-0.txt", #Inez: A Tale of the Alamo by Augusta J. Evans
    "https://www.gutenberg.org/files/2807/2807-0.txt",   #To Have and to Hold by Mary Johnston
    "https://www.gutenberg.org/files/21886/21886-0.txt", #Prisoners of Hope: A Tale of Colonial Virginia by Mary Johnston
    "https://www.gutenberg.org/files/25118/25118-0.txt", #When Grandmamma Was New: The Story of a Virginia Childhood by Marion Harland
    "https://www.gutenberg.org/files/46505/46505-0.txt", #Alone by Marion Harland
    "https://www.gutenberg.org/files/5622/5622-0.txt",   #At Last: A Novel by Marion Harland
    "https://www.gutenberg.org/files/36414/36414-0.txt", #Jessamine: A Novel by Marion Harland
    "https://www.gutenberg.org/files/48461/48461-0.txt", #Husks by Marion Harland
    "https://www.gutenberg.org/files/50512/50512-0.txt", #Mr. Wayt's Wife's Sister by Marion Harland
    "https://www.gutenberg.org/files/64117/64117-0.txt", #The Christmas Holly by Marion Harland
    "https://www.gutenberg.org/files/69636/69636-0.txt", #Salome Shepard, reformer by Helen M. Winslow
    "https://www.gutenberg.org/files/65290/65290-0.txt", #Among the Lindens by Evelyn Raymond
    "https://www.gutenberg.org/files/67567/67567-0.txt", #The Little Lady of the Horse by Evelyn Raymond
    "https://www.gutenberg.org/files/65223/65223-0.txt", #Mixed Pickles by Evelyn Raymond
    "https://www.gutenberg.org/files/15546/15546-0.txt", #The Last of the Peterkins by Lucretia P. Hale 
    "https://www.gutenberg.org/files/22052/22052-0.txt", #Standish of Standish: A Story of the Pilgrims by Jane G. Austin
    "https://www.gutenberg.org/files/67608/67608-0.txt", #Betty Alden: The first-born daughter of the Pilgrims by Jane G. Austin
    "https://www.gutenberg.org/files/4676/4676-0.txt",   #Outpost by Jane G. Austin
    "https://www.gutenberg.org/files/24828/24828-0.txt", #Margaret Montfort by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/24826/24826-0.txt", #Hildegarde's Holiday: A Story for Girls by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/22293/22293-0.txt", #Three Margarets by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/25448/25448-0.txt", #Peggy by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/27607/27607-0.txt", #Rosin the Beau by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/16473/16473-0.txt", #Queen Hildegarde by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/41603/41603-0.txt", #Toto's Merry Winter by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/35281/35281-0.txt", #The Joyous Story of Toto by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/7824/7824-0.txt",   #Melody : The Story of a Child by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/34218/34218-0.txt", #Hildegarde's Home by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/27251/27251-0.txt", #"Some Say"; Neighbours in Cyrus by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/files/23859/23859-0.txt", #A Venetian June by Anna Fuller
    "https://www.gutenberg.org/files/27949/27949-0.txt", #Daisy by Susan Warner
    "https://www.gutenberg.org/files/28376/28376-0.txt", #The Wide, Wide World by Susan Warner
    "https://www.gutenberg.org/files/8874/8874-0.txt",   #Queechy by Susan Warner
    "https://www.gutenberg.org/files/36159/36159-0.txt", #The Letter of Credit by Susan Warner
    "https://www.gutenberg.org/files/27618/27618-0.txt", #The End of a Coil by Susan Warner
    "https://www.gutenberg.org/files/26828/26828-0.txt", #A Red Wallflower by Susan Warner
    "https://www.gutenberg.org/files/30148/30148-0.txt", #The House in Town by Susan Warner
    "https://www.gutenberg.org/files/29824/29824-0.txt", #Diana by Susan Warner
    "https://www.gutenberg.org/files/18689/18689-0.txt", #The Wide, Wide World by Susan Warner
    "https://www.gutenberg.org/files/12963/12963-0.txt", #Melbourne House, Volume 1 by Susan Warner
    "https://www.gutenberg.org/files/30146/30146-0.txt", #What She Could by Susan Warner
    "https://www.gutenberg.org/files/28524/28524-0.txt", #Nobody by Susan Warner
    "https://www.gutenberg.org/files/30149/30149-0.txt", #Trading by Susan Warner
    "https://www.gutenberg.org/files/16918/16918-0.txt", #Hills of the Shatemuc by Susan Warner
    "https://www.gutenberg.org/files/8954/8954-0.txt",   #Lady Audley's Secret by M. E. Braddon
    "https://www.gutenberg.org/files/75840/75840-0.txt", #The trail of the serpent by M. E. Braddon
    "https://www.gutenberg.org/files/11720/11720-0.txt", #Fenton's Quest by M. E. Braddon
    "https://www.gutenberg.org/files/9189/9189-0.txt",   #Henry Dunbar: A Novel by M. E. Braddon
    "https://www.gutenberg.org/files/35485/35485-0.txt", #The Doctor's Wife: A Novel by M. E. Braddon
    "https://www.gutenberg.org/files/9475/9475-0.txt",   #The Lovels of Arden by M. E. Braddon
    "https://www.gutenberg.org/files/50037/50037-0.txt", #Wyllard's Weird: A Novel by M. E. Braddon
    "https://www.gutenberg.org/files/70938/70938-0.txt", #The day will come : a novel by M. E. Braddon
    "https://www.gutenberg.org/files/48020/48020-0.txt", #Aurora Floyd, Vol. 1 by M. E. Braddon
    "https://www.gutenberg.org/files/48021/48021-0.txt", #Aurora Floyd, Vol. 2 by M. E. Braddon
    "https://www.gutenberg.org/files/48022/48022-0.txt", #Aurora Floyd, Vol. 3 by M. E. Braddon
    "https://www.gutenberg.org/files/57405/57405-0.txt", #All along the River: A Novel by M. E. Braddon
    "https://www.gutenberg.org/files/10905/10905-0.txt", #Phantom Fortune, a Novel by M. E. Braddon
    "https://www.gutenberg.org/files/74385/74385-0.txt", #The Venetians : A novel by M. E. Braddon
    "https://www.gutenberg.org/files/9052/9052-0.txt",   #The Golden Calf by M. E. Braddon
    "https://www.gutenberg.org/files/9377/9377-0.txt",   #London Pride, Or, When the World Was Younger by M. E. Braddon
    "https://www.gutenberg.org/files/34542/34542-0.txt", #John Marchmont's Legacy, Volumes 1-3 by M. E. Braddon
    "https://www.gutenberg.org/files/73931/73931-0.txt", #The cloven foot : A novel by M. E. Braddon
    "https://www.gutenberg.org/files/74484/74484-0.txt", #The Octoroon by M. E. Braddon
    "https://www.gutenberg.org/files/9362/9362-0.txt",   #Birds of Prey by M. E. Braddon
    "https://www.gutenberg.org/files/76927/76927-0.txt", #Only a clod by M. E. Braddon
    "https://www.gutenberg.org/files/9102/9102-0.txt",   #Run to Earth: A Novel by M. E. Braddon
    "https://www.gutenberg.org/files/26236/26236-0.txt", #Vixen, Volume I. by M. E. Braddon
    "https://www.gutenberg.org/files/26237/26237-0.txt", #Vixen, Volume II. by M. E. Braddon
    "https://www.gutenberg.org/files/26238/26238-0.txt", #Vixen, Volume III. by M. E. Braddon
    "https://www.gutenberg.org/files/75125/75125-0.txt", #Eleanor's victory by M. E. Braddon
    "https://www.gutenberg.org/files/71631/71631-0.txt", #His darling sin by M. E. Braddon
    "https://www.gutenberg.org/files/76502/76502-0.txt", #The lady's mile : a novel by M. E. Braddon
    "https://www.gutenberg.org/files/9259/9259-0.txt",   #Charlotte's Inheritance by M. E. Braddon
    "https://www.gutenberg.org/files/75410/75410-0.txt", #The fatal three, vol. I by M. E. Braddon
    "https://www.gutenberg.org/files/75411/75411-0.txt", #The fatal three, vol. II by M. E. Braddon
    "https://www.gutenberg.org/files/75412/75412-0.txt", #The fatal three, vol. III by M. E. Braddon
    "https://www.gutenberg.org/files/75506/75506-0.txt", #Asphodel : a novel by M. E. Braddon
    "https://www.gutenberg.org/files/75875/75875-0.txt", #Lucius Davoren; or, Publicans and sinners, vol. 1 by M. E. Braddon
    "https://www.gutenberg.org/files/75876/75876-0.txt", #Lucius Davoren; or, Publicans and sinners, vol. 2 by M. E. Braddon
    "https://www.gutenberg.org/files/75877/75877-0.txt", #Lucius Davoren; or, Publicans and sinners, vol. 3 by M. E. Braddon
    "https://www.gutenberg.org/files/77631/77631-0.txt", #Rupert Godwin : A novel by M. E. Braddon
    "https://www.gutenberg.org/files/41339/41339-0.txt", #Mount Royal: A Novel. Volume 1 of 3 by M. E. Braddon
    "https://www.gutenberg.org/files/67237/67237-0.txt", #An open verdict : a novel, volume 1 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/files/68040/68040-0.txt", #An open verdict : a novel, volume 3 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/files/57086/57086-0.txt", #A Strange World: A Novel. Volume 1 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/files/41374/41374-0.txt", #Mohawks: A Novel. Volume 1 of 3 by M. E. Braddon
    "https://www.gutenberg.org/files/41375/41375-0.txt", #Mohawks: A Novel. Volume 2 of 3 by M. E. Braddon
    "https://www.gutenberg.org/files/23641/23641-0.txt", #The Forsaken Inn: A Novel by Anna Katharine Green
    "https://www.gutenberg.org/files/4047/4047-0.txt",   #The Leavenworth Case by Anna Katharine Green
    "https://www.gutenberg.org/files/21617/21617-0.txt", #That Affair Next Door by Anna Katharine Green
    "https://www.gutenberg.org/files/1167/1167-0.txt",   #A Strange Disappearance by Anna Katharine Green
    "https://www.gutenberg.org/files/33301/33301-0.txt", #The Sword of Damocles: A Story of New York Life by Anna Katharine Green
    "https://www.gutenberg.org/files/31681/31681-0.txt", #Hand and Ring by Anna Katharine Green
    "https://www.gutenberg.org/files/5162/5162-0.txt",   #Agatha Webb by Anna Katharine Green
    "https://www.gutenberg.org/files/33305/33305-0.txt", #Lost Man's Lane: A Second Episode in the Life of Amelia Butterworth by Green
    "https://www.gutenberg.org/files/32439/32439-0.txt", #The Doctor, his Wife, and the Clock by Anna Katharine Green
    "https://www.gutenberg.org/files/33695/33695-0.txt", #X Y Z: A Detective Story by Anna Katharine Green
    "https://www.gutenberg.org/files/36758/36758-0.txt", #Cynthia Wakeham's Money by Anna Katharine Green
    "https://www.gutenberg.org/files/22809/22809-0.txt", #The Hermit Of ——— Street by Anna Katharine Green
    "https://www.gutenberg.org/files/56787/56787-0.txt", #7 to 12: A Detective Story by Anna Katharine Green
    "https://www.gutenberg.org/files/57643/57643-0.txt", #Doctor Izard by Anna Katharine Green
    "https://www.gutenberg.org/files/6805/6805-0.txt",   #The Mill Mystery by Anna Katharine Green
    "https://www.gutenberg.org/files/22806/22806-0.txt", #The Bronze Hand by Anna Katharine Green
    "https://www.gutenberg.org/files/24750/24750-0.txt", #Mizora: A Prophecy by Mary E. Bradley Lane
    "https://www.gutenberg.org/files/770/770-0.txt",     #The Story of the Treasure Seekers by E. Nesbit
    "https://www.gutenberg.org/files/40814/40814-0.txt", #Ruth Hall: A Domestic Tale of the Present Time by Fanny Fern
    "https://www.gutenberg.org/files/41542/41542-0.txt", #Rose Clark by Fanny Fern
    "https://www.gutenberg.org/files/1905/1905-0.txt",   #The Governess; Or, The Little Female Academy by Sarah Fielding
    "https://www.gutenberg.org/files/79731/79731-0.txt", #On the edge of a moor by Amy Le Feuvre
    "https://www.gutenberg.org/files/22243/22243-0.txt", #Dwell Deep; or, Hilda Thorn's Life Story by Amy Le Feuvre
    "https://www.gutenberg.org/files/11470/11470-0.txt", #His big opportunity by Amy Le Feuvre
    "https://www.gutenberg.org/files/22232/22232-0.txt", #The Carved Cupboard by Amy Le Feuvre
    "https://www.gutenberg.org/files/10777/10777-0.txt", #Probable Sons by Amy Le Feuvre
    "https://www.gutenberg.org/files/76174/76174-0.txt", #Legend-led by Amy Le Feuvre
    "https://www.gutenberg.org/files/72454/72454-0.txt", #What the wind did by Amy Le Feuvre
    "https://www.gutenberg.org/files/10880/10880-0.txt", #Teddy's Button by Amy Le Feuvre
    "https://www.gutenberg.org/files/35538/35538-0.txt", #The Squatter and the Don by María Amparo Ruiz de Burton
    "https://www.gutenberg.org/files/79593/79593-0.txt", #Work, wait, win by Ruth Lamb
    "https://www.gutenberg.org/files/73416/73416-0.txt", #Of no account by Ruth Lamb
    "https://www.gutenberg.org/files/77531/77531-0.txt", #Midsummer at Hay-Lodge by Ruth Lamb
    "https://www.gutenberg.org/files/78365/78365-0.txt", #Only a girl-wife by Ruth Lamb
    "https://www.gutenberg.org/files/78930/78930-0.txt", #Taught by experience by Ruth Lamb
    "https://www.gutenberg.org/files/54060/54060-0.txt", #Beyond the Gates by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/18646/18646-0.txt", #Gypsy's Cousin Joy by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/48443/48443-0.txt", #A Singular Life by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/18582/18582-0.txt", #Gypsy Breynton by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/30540/30540-0.txt", #The Gates Between by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/54230/54230-0.txt", #The Gates Ajar by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/34256/34256-0.txt", #The Supply at Saint Agatha's by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/files/2770/2770-0.txt",   #Five Little Peppers and How They Grew by Margaret Sidney
    "https://www.gutenberg.org/files/5632/5632-0.txt",   #Five Little Peppers Midway by Margaret Sidney
    "https://www.gutenberg.org/files/71146/71146-0.txt", #Phronsie Pepper : The youngest of the "Five Little Peppers" by Margaret Sidney
    "https://www.gutenberg.org/files/7498/7498-0.txt",   #Five Little Peppers Grown Up by Margaret Sidney
    "https://www.gutenberg.org/files/69461/69461-0.txt", #Rondah; or, thirty-three years in a star by Florence Carpenter Dieudonné
    "https://www.gutenberg.org/files/10433/10433-0.txt", #A Flock of Girls and Boys by Nora Perry
    "https://www.gutenberg.org/files/41256/41256-0.txt", #Memoirs of Emma Courtney by Mary Hays
    "https://www.gutenberg.org/files/36433/36433-0.txt", #Chronicles of the Schonberg-Cotta Family by Elizabeth Rundle Charles
    "https://www.gutenberg.org/files/75740/75740-0.txt", #The Draytons and the Davenants : A story of the Civil Wars by Charles
    "https://www.gutenberg.org/files/61247/61247-0.txt", #Attila and His Conquerors: A Story of the Days of St. Patrick and St. Leo the…
    "https://www.gutenberg.org/files/75741/75741-0.txt", #On both sides of the sea : A story of the Commonwealth and the Restoration
    "https://www.gutenberg.org/files/9387/9387-0.txt",   #Theresa Marchmont, or, the Maid of Honour: A Tale by Mrs. Gore
    "https://www.gutenberg.org/files/12352/12352-0.txt", #Iola Leroy; Or, Shadows Uplifted by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/files/11053/11053-0.txt", #Minnie's sacrifice by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/files/11022/11022-0.txt", #Sowing and reaping : a temperance story by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/files/11056/11056-0.txt", #Trial and triumph by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/files/30366/30366-0.txt", #Zoe by Evelyn Whitaker
    "https://www.gutenberg.org/files/73760/73760-0.txt", #Laddie, and Miss Toosey's mission by Evelyn Whitaker
    "https://www.gutenberg.org/files/3230/3230-0.txt",   #The Counterpane Fairy by Katharine Pyle
    "https://www.gutenberg.org/files/36561/36561-0.txt", #The Widow Barnaby. Vol. 1 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/files/36562/36562-0.txt", #The Widow Barnaby. Vol. 2 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/files/36563/36563-0.txt", #The Widow Barnaby. Vol. 3 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/files/36686/36686-0.txt", #The Vicar of Wrexhill by Frances Milton Trollope
    "https://www.gutenberg.org/files/33259/33259-0.txt", #The Day of His Youth by Alice Brown
    "https://www.gutenberg.org/files/76408/76408-0.txt", #Willy's travels on the railroad : Intended for young children by Mrs. Marcet
    "https://www.gutenberg.org/files/58002/58002-0.txt", #Bertha's Visit to Her Uncle in England; vol. 1 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/files/58003/58003-0.txt", #Bertha's Visit to Her Uncle in England; vol. 2 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/files/58004/58004-0.txt", #Bertha's Visit to Her Uncle in England; vol. 3 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/files/12361/12361-0.txt", #The Mother's Recompense, Volume 1 by Grace Aguilar
    "https://www.gutenberg.org/files/12362/12362-0.txt", #The Mother's Recompense, Volume 2 by Grace Aguilar
    "https://www.gutenberg.org/files/36648/36648-0.txt", #Home Influence: A Tale for Mothers and Daughters by Grace Aguilar
    "https://www.gutenberg.org/files/18387/18387-0.txt", #The Days of Bruce: A Story from Scottish History. Vol. 1 by Grace Aguilar
    "https://www.gutenberg.org/files/12725/12725-0.txt", #The Vale of Cedars; Or, The Martyr by Grace Aguilar
    "https://www.gutenberg.org/files/18418/18418-0.txt", #A Crooked Path: A Novel by Mrs. Alexander
    "https://www.gutenberg.org/files/47338/47338-0.txt", #Kate Vernon: A Tale. Vol. 1 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/files/53356/53356-0.txt", #Kate Vernon: A Tale. Vol. 2 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/files/53668/53668-0.txt", #Kate Vernon: A Tale. Vol. 3 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/files/49714/49714-0.txt", #At Bay by Mrs. Alexander
    "https://www.gutenberg.org/files/41740/41740-0.txt", #Ralph Wilton's weird by Mrs. Alexander
    "https://www.gutenberg.org/files/61804/61804-0.txt", #Sheer Off: A Tale by A. L. O. E.
    "https://www.gutenberg.org/files/53581/53581-0.txt", #Flora by A. L. O. E.
    "https://www.gutenberg.org/files/29863/29863-0.txt", #The Rambles of a Rat by A. L. O. E.
    "https://www.gutenberg.org/files/73660/73660-0.txt", #The robbers' cave : A tale of Italy by A. L. O. E.
    "https://www.gutenberg.org/files/25516/25516-0.txt", #The Crown of Success by A. L. O. E.
    "https://www.gutenberg.org/files/35705/35705-0.txt", #The Spanish Cavalier: A Story of Seville by A. L. O. E.
    "https://www.gutenberg.org/files/74306/74306-0.txt", #Life in the Eagle's Nest : A tale of Afghanistan by A. L. O. E.
    "https://www.gutenberg.org/files/35533/35533-0.txt", #The Haunted Room: A Tale by A. L. O. E.
    "https://www.gutenberg.org/files/60486/60486-0.txt", #Idols in the Heart: A Tale by A. L. O. E.
    "https://www.gutenberg.org/files/71906/71906-0.txt", #The adopted son : or, illustrations of the Lord's prayer by A. L. O. E.
    "https://www.gutenberg.org/files/73200/73200-0.txt", #The sailor's home : Or, the girdle of truth by A. L. O. E.
    "https://www.gutenberg.org/files/60149/60149-0.txt", #Pride and His Prisoners by A. L. O. E.
    "https://www.gutenberg.org/files/59619/59619-0.txt", #Beyond the Black Waters by A. L. O. E.
    "https://www.gutenberg.org/files/61280/61280-0.txt", #The Young Pilgrim: A Tale Illustrative of "The Pilgrim's Progress" by A. L. O. E.
    "https://www.gutenberg.org/files/65365/65365-0.txt", #The Story of a Needle by A. L. O. E.
    "https://www.gutenberg.org/files/68179/68179-0.txt", #The triumph over Midian by A. L. O. E.
    "https://www.gutenberg.org/files/73511/73511-0.txt", #The Hartley brothers : or, The Knights of Saint John by A. L. O. E.
    "https://www.gutenberg.org/files/73275/73275-0.txt", #The battle of life : or, What is a Christian by A. L. O. E.
    "https://www.gutenberg.org/files/72968/72968-0.txt", #Friend and foe : Or, the breastplate of righteousness by A. L. O. E.
    "https://www.gutenberg.org/files/76281/76281-0.txt", #The wanderer in Africa : A tale illustrative of the thirty-second Psalm
    "https://www.gutenberg.org/files/73027/73027-0.txt", #Percival's picture gallery by A. L. O. E.
    "https://www.gutenberg.org/files/77568/77568-0.txt", #The straight road is shortest and surest by A. L. O. E.
    "https://www.gutenberg.org/files/74662/74662-0.txt", #The mirror and the bracelet : or, Little bullets from Batala by A. L. O. E.
    "https://www.gutenberg.org/files/77916/77916-0.txt", #Dora's mistake : A story by A. L. O. E.
    "https://www.gutenberg.org/files/71321/71321-0.txt", #The convict's child : or, the helmet of hope. by A. L. O. E.
    "https://www.gutenberg.org/files/78512/78512-0.txt", #The golden fleece : or, Who wins the prize? by A. L. O. E.
    "https://www.gutenberg.org/files/62631/62631-0.txt", #Three Bright Girls: A Story of Chance and Mischance by Annie E. Armstrong
    "https://www.gutenberg.org/files/56819/56819-0.txt", #The Babes in the Basket; or, Daph and Her Charge by Sarah S. Baker
    "https://www.gutenberg.org/files/68677/68677-0.txt", #Timid Lucy by Sarah S. Baker
    "https://www.gutenberg.org/files/64320/64320-0.txt", #The Manchester Man by Mrs. G. Linnaeus Banks
    "https://www.gutenberg.org/files/38212/38212-0.txt", #The Making of William Edwards; or, The Story of the Bridge of Beauty by Banks
    "https://www.gutenberg.org/files/18957/18957-0.txt", #Strangers at Lisconnel by Jane Barlow
    "https://www.gutenberg.org/files/75492/75492-0.txt", #The Dancing Faun by Florence Farr
    "https://www.gutenberg.org/files/15315/15315-0.txt", #Gladys, the Reaper by Anne Beale
    "https://www.gutenberg.org/files/50751/50751-0.txt", #The Teacup Club by Elisa Armstrong Bengough
    "https://www.gutenberg.org/files/7963/7963-0.txt",   #The Eskdale Herd-boy by Mrs. Blackford
    "https://www.gutenberg.org/files/37533/37533-0.txt", #Bungay Castle: A Novel. v. 1/2 by Mrs. Bonhote
    "https://www.gutenberg.org/files/17191/17191-0.txt", #The Actress in High Life by Sue Petigru Bowen
    "https://www.gutenberg.org/files/41196/41196-0.txt", #Self-control: A Novel by Mary Brunton
    "https://www.gutenberg.org/files/38510/38510-0.txt", #Discipline by Mary Brunton
    "https://www.gutenberg.org/files/55744/55744-0.txt", #The Exclusives (vol. 1 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/55745/55745-0.txt", #The Exclusives (vol. 2 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/55746/55746-0.txt", #The Exclusives (vol. 3 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/56433/56433-0.txt", #The Manoeuvring Mother (vol. 1 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/56434/56434-0.txt", #The Manoeuvring Mother (vol. 2 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/56435/56435-0.txt", #The Manoeuvring Mother (vol. 3 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/files/67669/67669-0.txt", #A Marriage in High Life, Volume I by Lady Scott
    "https://www.gutenberg.org/files/67670/67670-0.txt", #A Marriage in High Life, Volume II by Lady Scott
    "https://www.gutenberg.org/files/18777/18777-0.txt", #Ruth Arnold : or, The country cousin by Lucy Byerley
    "https://www.gutenberg.org/files/40659/40659-0.txt", #Materfamilias by Ada Cambridge
    "https://www.gutenberg.org/files/37866/37866-0.txt", #A Humble Enterprise by Ada Cambridge
    "https://www.gutenberg.org/files/38083/38083-0.txt", #A Mere Chance: A Novel. Vol. 1 by Ada Cambridge
    "https://www.gutenberg.org/files/38084/38084-0.txt", #A Mere Chance: A Novel. Vol. 2 by Ada Cambridge
    "https://www.gutenberg.org/files/38085/38085-0.txt", #A Mere Chance: A Novel. Vol. 3 by Ada Cambridge
    "https://www.gutenberg.org/files/50476/50476-0.txt", #The Three Miss Kings: An Australian Story by Ada Cambridge
    "https://www.gutenberg.org/files/73287/73287-0.txt", #In two years' time, Vol. 1 (of 2) by Ada Cambridge
    "https://www.gutenberg.org/files/18385/18385-0.txt", #Vera Nevill : or, Poor wisdom's chance by Mrs. H. Lovett Cameron
    "https://www.gutenberg.org/files/22214/22214-0.txt", #Molly Bawn by Duchess
    "https://www.gutenberg.org/files/35228/35228-0.txt", #Airy Fairy Lilian by Duchess
    "https://www.gutenberg.org/files/31825/31825-0.txt", #Portia; Or, By Passions Rocked by Duchess
    "https://www.gutenberg.org/files/35384/35384-0.txt", #Mrs. Geoffrey by Duchess
    "https://www.gutenberg.org/files/33312/33312-0.txt", #Faith and Unfaith: A Novel by Duchess
    "https://www.gutenberg.org/files/19175/19175-0.txt", #A Little Rebel: A Novel by Duchess
    "https://www.gutenberg.org/files/16053/16053-0.txt", #The Haunted Chamber: A Novel by Duchess
    "https://www.gutenberg.org/files/31492/31492-0.txt", #Rossmoyne by Duchess
    "https://www.gutenberg.org/files/55398/55398-0.txt", #Phyllis by Duchess
    "https://www.gutenberg.org/files/21641/21641-0.txt", #April's Lady: A Novel by Duchess
    "https://www.gutenberg.org/files/16137/16137-0.txt", #The Hoyden by Duchess
    "https://www.gutenberg.org/files/69494/69494-0.txt", #The professor's experiment: A novel, Vol. 1 (of 3) by Duchess
    "https://www.gutenberg.org/files/69495/69495-0.txt", #The professor's experiment: A novel, Vol. 2 (of 3) by Duchess
    "https://www.gutenberg.org/files/69496/69496-0.txt", #The professor's experiment: A novel, Vol. 3 (of 3) by Duchess
    "https://www.gutenberg.org/files/27839/27839-0.txt", #Only an Irish Girl by Duchess
    "https://www.gutenberg.org/files/27838/27838-0.txt", #A Bachelor's Dream by Duchess
    "https://www.gutenberg.org/files/68277/68277-0.txt", #The blood of the vampire by Florence Marryat
    "https://www.gutenberg.org/files/78503/78503-0.txt", #A fatal silence, vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/78031/78031-0.txt", #How they loved him, Vol. 1 (of 3) : A novel by Florence Marryat
    "https://www.gutenberg.org/files/78111/78111-0.txt", #How they loved him, Vol. 2 (of 3) : A novel by Florence Marryat
    "https://www.gutenberg.org/files/75726/75726-0.txt", #Driven to bay, Vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/75727/75727-0.txt", #Driven to bay, Vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/75728/75728-0.txt", #Driven to bay, Vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/76579/76579-0.txt", #The strange transfiguration of Hannah Stubbs by Florence Marryat
    "https://www.gutenberg.org/files/69286/69286-0.txt", #The Hampstead mystery: a novel. Volume 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/69217/69217-0.txt", #The Hampstead mystery: a novel. Volume 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/71035/71035-0.txt", #The Hampstead mystery: a novel. Volume 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/75274/75274-0.txt", #A crown of shame, volume 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/75275/75275-0.txt", #A crown of shame, volume 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/75276/75276-0.txt", #A crown of shame, volume 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/73972/73972-0.txt", #A bankrupt heart, Vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/73973/73973-0.txt", #A bankrupt heart, Vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/73974/73974-0.txt", #A bankrupt heart, Vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/78292/78292-0.txt", #A broken blossom vol. 1 of 3 by Florence Marryat
    "https://www.gutenberg.org/files/76780/76780-0.txt", #A broken blossom, vol. 2 of 3 by Florence Marryat
    "https://www.gutenberg.org/files/76781/76781-0.txt", #A broken blossom, vol. 3 of 3 by Florence Marryat
    "https://www.gutenberg.org/files/78596/78596-0.txt", #A fatal silence, vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/78598/78598-0.txt", #A fatal silence, vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/files/25656/25656-0.txt", #The Mystery of a Turkish Bath by Rita
    "https://www.gutenberg.org/files/71164/71164-0.txt", #Two bad blue eyes by Rita
    "https://www.gutenberg.org/files/76994/76994-0.txt", #Neesby Court : or, Our pretty cousin by Ethel S. Cann
    "https://www.gutenberg.org/files/40083/40083-0.txt", #Mollie's Prince: A Novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/16080/16080-0.txt", #Uncle Max by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/28717/28717-0.txt", #Wee Wifie by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/28463/28463-0.txt", #Not Like Other Girls by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/22883/22883-0.txt", #Doctor Luttrell's First Patient by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/28651/28651-0.txt", #Our Bessie by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/35901/35901-0.txt", #Heriot's Choice: A Tale by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/6850/6850-0.txt",   #Esther : a book for girls by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/48228/48228-0.txt", #Averil by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/74805/74805-0.txt", #Queenie's whim, Volume 1 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/74806/74806-0.txt", #Queenie's whim, Volume 2 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/74807/74807-0.txt", #Queenie's whim, Volume 3 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/files/63361/63361-0.txt", #Cottage Folk by Alice Vansittart Strettel Carr
    "https://www.gutenberg.org/files/63202/63202-0.txt", #Margaret Maliphant by Alice Vansittart Strettel Carr
    "https://www.gutenberg.org/files/63418/63418-0.txt", #Poor Blossom: The Story of a Horse by Edith Carrington
    "https://www.gutenberg.org/files/43449/43449-0.txt", #Mrs. Severn: A Novel, Vol. 1 (of 3) by Mary Elizabeth Carter
    "https://www.gutenberg.org/files/38525/38525-0.txt", #The Sylph, Volume I and II by Duchess of Devonshire Georgiana Spencer Cavendish
    "https://www.gutenberg.org/files/15799/15799-0.txt", #Walter Harland : or, Memories of the past by Harriet S. Caswell
    "https://www.gutenberg.org/files/6909/6909-0.txt",   #Old Caravan Days by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/41273/41273-0.txt", #The Story of Tonty by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/18631/18631-0.txt", #The Lady of Fort St. John by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/50418/50418-0.txt", #The Romance of Dollard by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/18423/18423-0.txt", #Old Kaskaskia by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/76984/76984-0.txt", #Rocky Fork by Mary Hartwell Catherwood
    "https://www.gutenberg.org/files/19020/19020-0.txt", #The Danvers Jewels, and Sir Charles Danvers by Mary Cholmondeley
    "https://www.gutenberg.org/files/14885/14885-0.txt", #Red Pottage by Mary Cholmondeley
    "https://www.gutenberg.org/files/40408/40408-0.txt", #A Devotee: An Episode in the Life of a Butterfly by Mary Cholmondeley
    "https://www.gutenberg.org/files/37973/37973-0.txt", #Diana Tempest, Volume I by Mary Cholmondeley
    "https://www.gutenberg.org/files/37974/37974-0.txt", #Diana Tempest, Volume II by Mary Cholmondeley
    "https://www.gutenberg.org/files/37975/37975-0.txt", #Diana Tempest, Volume III by Mary Cholmondeley
    "https://www.gutenberg.org/files/41329/41329-0.txt", #Mrs. Dorriman: A Novel. Volume 1 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/files/41330/41330-0.txt", #Mrs. Dorriman: A Novel. Volume 2 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/files/41331/41331-0.txt", #Mrs. Dorriman: A Novel. Volume 3 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/files/8151/8151-0.txt",   #Miss Merivale's Mistake by Mrs. Henry Clarke
    "https://www.gutenberg.org/files/38791/38791-0.txt", #The Bushranger's Secret by Mrs. Henry Clarke
    "https://www.gutenberg.org/files/71769/71769-0.txt", #A tragedy of love and hate : or, a woman's vow by Bertha M. Clay
    "https://www.gutenberg.org/files/22916/22916-0.txt", #Left at home : or, The heart's resting place by Mary L. Code
    "https://www.gutenberg.org/files/75403/75403-0.txt", #Aunt Anne, Vol. 1 (of 2) by Mrs. W. K. Clifford
    "https://www.gutenberg.org/files/75404/75404-0.txt", #Aunt Anne, Vol. 2 (of 2) by Mrs. W. K. Clifford
    "https://www.gutenberg.org/files/42408/42408-0.txt", #Growing Up: A Story of the Girlhood of Judith Mackenzie by Mrs. Nathaniel Conklin
    "https://www.gutenberg.org/files/10322/10322-0.txt", #Miss Prudence: A Story of Two Girls' Lives. by Mrs. Nathaniel Conklin
    "https://www.gutenberg.org/files/37003/37003-0.txt", #Tessa Wadsworth's Discipline: A Story of the Development of a Young Girl's Life
    "https://www.gutenberg.org/files/1927/1927-0.txt",   #Elinor Wyllys; Or, The Young Folk of Longbridge: A Tale. Volume 1 by Cooper
    "https://www.gutenberg.org/files/1928/1928-0.txt",   #Elinor Wyllys; Or, The Young Folk of Longbridge: A Tale. Volume 2 by Cooper
    "https://www.gutenberg.org/files/62824/62824-0.txt", #When the Sea Gives Up Its Dead: A Thrilling Detective Story by Mrs. George Corbett
    "https://www.gutenberg.org/files/56876/56876-0.txt", #New Amazonia: A Foretaste of the Future by Mrs. George Corbett
    "https://www.gutenberg.org/files/58082/58082-0.txt", #The Adventures of an Ugly Girl by Mrs. George Corbett
    "https://www.gutenberg.org/files/30498/30498-0.txt", #Two maiden aunts by Mary H. Debenham
    "https://www.gutenberg.org/files/65018/65018-0.txt", #A Fool in Spots by Hallie Erminie Rives
    "https://www.gutenberg.org/files/68207/68207-0.txt", #As the hart panteth by Hallie Erminie Rives
    "https://www.gutenberg.org/files/68586/68586-0.txt", #Smoking flax by Hallie Erminie Rives
    "https://www.gutenberg.org/files/54093/54093-0.txt", #A Valiant Ignorance; vol. 1 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/files/54094/54094-0.txt", #A Valiant Ignorance; vol. 2 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/files/55550/55550-0.txt", #A Valiant Ignorance; vol. 3 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/files/67437/67437-0.txt", #Dr. Paull's Theory: A Romance by Alice M. Diehl
    "https://www.gutenberg.org/files/65755/65755-0.txt", #Jill, Vol. 1 (of 2) by E. A. Dillwyn
    "https://www.gutenberg.org/files/65758/65758-0.txt", #Jill, Vol. 2 (of 2) by E. A. Dillwyn
    "https://www.gutenberg.org/files/28237/28237-0.txt", #A Vanished Hand by Sarah Doudney
    "https://www.gutenberg.org/files/73473/73473-0.txt", #Louie's married life by Sarah Doudney
    "https://www.gutenberg.org/files/54596/54596-0.txt", #Nelly Channell by Sarah Doudney
    "https://www.gutenberg.org/files/56513/56513-0.txt", #The Simple Adventures of a Memsahib by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/45925/45925-0.txt", #An American Girl in London by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/15966/15966-0.txt", #A Voyage of Consolation by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/4547/4547-0.txt",   #The Story of Sonny Sahib by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/18051/18051-0.txt", #Hilda: A Story of Calcutta by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/5102/5102-0.txt",   #The Path of a Star by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/53036/53036-0.txt", #His Honour, and a Lady by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/14490/14490-0.txt", #A Daughter of To-Day by Sara Jeannette Duncan
    "https://www.gutenberg.org/files/20080/20080-0.txt", #Little Pollie : or, A bunch of violets by Gertrude P. Dyer
    "https://www.gutenberg.org/files/48260/48260-0.txt", #Geoffrey the Lollard by Frances Eastwood
    "https://www.gutenberg.org/files/12442/12442-0.txt", #In the Days of My Youth: A Novel by Amelia B. Edwards
    "https://www.gutenberg.org/files/8383/8383-0.txt",   #Monsieur Maurice by Amelia B. Edwards
    "https://www.gutenberg.org/files/37707/37707-0.txt", #A Night on the Borders of the Black Forest by Amelia B. Edwards
    "https://www.gutenberg.org/files/67733/67733-0.txt", #A Girton Girl by Annie Edwards
    "https://www.gutenberg.org/files/43077/43077-0.txt", #A Clerk of Oxford, and His Adventures in the Barons' War by Evelyn Everett-Green
    "https://www.gutenberg.org/files/70089/70089-0.txt", #Drifted ashore; or, a child without a name by Evelyn Everett-Green
    "https://www.gutenberg.org/files/42230/42230-0.txt", #Esther's Charge: A Story for Girls by Evelyn Everett-Green
    "https://www.gutenberg.org/files/15958/15958-0.txt", #French and English: A Story of the Struggle in America by Evelyn Everett-Green
    "https://www.gutenberg.org/files/54994/54994-0.txt", #Squib and His Friends by Evelyn Everett-Green
    "https://www.gutenberg.org/files/13227/13227-0.txt", #The Lord of Dynevor: A Tale of the Times of Edward the First by Everett-Green
    "https://www.gutenberg.org/files/13404/13404-0.txt", #Tom Tufton's Travels by Evelyn Everett-Green
    "https://www.gutenberg.org/files/15670/15670-0.txt", #The Secret Chamber at Chad by Evelyn Everett-Green
    "https://www.gutenberg.org/files/68596/68596-0.txt", #Eustace Marchmont: A friend of the people by Evelyn Everett-Green
    "https://www.gutenberg.org/files/16654/16654-0.txt", #The Lost Treasure of Trevlyn: A Story of the Days of the Gunpowder Plot
    "https://www.gutenberg.org/files/13183/13183-0.txt", #In the Days of Chivalry: A Tale of the Times of the Black Prince by Everett-Green
    "https://www.gutenberg.org/files/54940/54940-0.txt", #Monica: A Novel, Volume 1 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/54941/54941-0.txt", #Monica: A Novel, Volume 2 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/54942/54942-0.txt", #Monica: A Novel, Volume 3 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/63182/63182-0.txt", #Pat the Lighthouse Boy by Evelyn Everett-Green
    "https://www.gutenberg.org/files/70305/70305-0.txt", #Torwood's trust : A novel (Vol. 1 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/70306/70306-0.txt", #Torwood's trust : A novel (Vol. 2 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/70307/70307-0.txt", #Torwood's trust : A novel (Vol. 3 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/files/19360/19360-0.txt", #Six to Sixteen: A Story for Girls by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/5601/5601-0.txt",   #Jan of the Windmill: A Story of the Plains by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/17772/17772-0.txt", #Mrs. Overtheway's Remembrances by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/18077/18077-0.txt", #We and the World: A Book for Boys. Part I by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/18156/18156-0.txt", #We and the World: A Book for Boys. Part II by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/19859/19859-0.txt", #A Flat Iron for a Farthing; or, Some Passages in the Life of an only Son by Ewing
    "https://www.gutenberg.org/files/33880/33880-0.txt", #The Land of Lost Toys by Juliana Horatia Ewing
    "https://www.gutenberg.org/files/69638/69638-0.txt", #Nineteen hundred? A forecast and a story by Marianne Farningham
    "https://www.gutenberg.org/files/63121/63121-0.txt", #True Love: A Story of English Domestic Life by Sarah E. Farro
    "https://www.gutenberg.org/files/9963/9963-0.txt",   #Elsie's Girlhood by Martha Finley
    "https://www.gutenberg.org/files/6440/6440-0.txt",   #Elsie Dinsmore by Martha Finley
    "https://www.gutenberg.org/files/14875/14875-0.txt", #Elsie's children by Martha Finley
    "https://www.gutenberg.org/files/17496/17496-0.txt", #Elsie at Home by Martha Finley
    "https://www.gutenberg.org/files/14874/14874-0.txt", #Elsie's Womanhood by Martha Finley
    "https://www.gutenberg.org/files/18058/18058-0.txt", #Elsie's Vacation and After Events by Martha Finley
    "https://www.gutenberg.org/files/45944/45944-0.txt", #Elsie Yachting with the Raymonds by Martha Finley
    "https://www.gutenberg.org/files/45963/45963-0.txt", #Mildred at Home: With Something About Her Relatives and Friends. by Martha Finley
    "https://www.gutenberg.org/files/45651/45651-0.txt", #Mildred and Elsie by Martha Finley
    "https://www.gutenberg.org/files/48249/48249-0.txt", #Signing the Contract, and What It Cost by Martha Finley
    "https://www.gutenberg.org/files/46010/46010-0.txt", #Elsie's Journey on Inland Waters by Martha Finley
    "https://www.gutenberg.org/files/46250/46250-0.txt", #The Thorn in the Nest by Martha Finley
    "https://www.gutenberg.org/files/14280/14280-0.txt", #Holidays at Roselands by Martha Finley
    "https://www.gutenberg.org/files/46317/46317-0.txt", #Ella Clinton; or, By Their Fruits Ye Shall Know Them by Martha Finley
    "https://www.gutenberg.org/files/14534/14534-0.txt", #Christmas with Grandma Elsie by Martha Finley
    "https://www.gutenberg.org/files/14488/14488-0.txt", #Elsie's Kith and Kin by Martha Finley
    "https://www.gutenberg.org/files/14566/14566-0.txt", #Elsie's Motherhood by Martha Finley
    "https://www.gutenberg.org/files/32225/32225-0.txt", #Elsie at Viamede by Martha Finley
    "https://www.gutenberg.org/files/46537/46537-0.txt", #Mildred at Roselands by Martha Finley
    "https://www.gutenberg.org/files/42870/42870-0.txt", #Mildred Keith by Martha Finley
    "https://www.gutenberg.org/files/48356/48356-0.txt", #Elsie at Ion by Martha Finley
    "https://www.gutenberg.org/files/14910/14910-0.txt", #Elsie at the World's Fair by Martha Finley
    "https://www.gutenberg.org/files/38353/38353-0.txt", #Elsie's Widowhood by Martha Finley
    "https://www.gutenberg.org/files/14379/14379-0.txt", #Elsie at Nantucket by Martha Finley
    "https://www.gutenberg.org/files/46437/46437-0.txt", #The Tragedy of Wild River Valley by Martha Finley
    "https://www.gutenberg.org/files/38978/38978-0.txt", #Mildred's New Daughter by Martha Finley
    "https://www.gutenberg.org/files/13379/13379-0.txt", #The Two Elsies by Martha Finley
    "https://www.gutenberg.org/files/14883/14883-0.txt", #Grandmother Elsie by Martha Finley
    "https://www.gutenberg.org/files/67184/67184-0.txt", #Elsie and the Raymonds by Martha Finley
    "https://www.gutenberg.org/files/67309/67309-0.txt", #Elsie's Friends at Woodburn by Martha Finley
    "https://www.gutenberg.org/files/32163/32163-0.txt", #Elsie on the Hudson by Martha Finley
    "https://www.gutenberg.org/files/67058/67058-0.txt", #Mildred's Married Life, and a Winter with Elsie Dinsmore by Martha Finley
    "https://www.gutenberg.org/files/32103/32103-0.txt", #Elsie in the South by Martha Finley
    "https://www.gutenberg.org/files/52572/52572-0.txt", #Stories of a governess by Annie Fisler
    "https://www.gutenberg.org/files/2950/2950-0.txt",   #The Midnight Queen by May Agnes Fleming
    "https://www.gutenberg.org/files/19512/19512-0.txt", #Kate Danton, or, Captain Danton's Daughters: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/41672/41672-0.txt", #A Changed Heart: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/35462/35462-0.txt", #Sharing Her Crime: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/15875/15875-0.txt", #The Unseen Bridegroom; Or, Wedded For a Week by May Agnes Fleming
    "https://www.gutenberg.org/files/33664/33664-0.txt", #Norine's Revenge, and, Sir Noel's Heir by May Agnes Fleming
    "https://www.gutenberg.org/files/7063/7063-0.txt",   #A Terrible Secret: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/43489/43489-0.txt", #The Gypsy Queen's Vow by May Agnes Fleming
    "https://www.gutenberg.org/files/35035/35035-0.txt", #The Actress' Daughter: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/72860/72860-0.txt", #The queen of the isle : A novel by May Agnes Fleming
    "https://www.gutenberg.org/files/35931/35931-0.txt", #Sir Noel's Heir: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/files/15317/15317-0.txt", #The Baronet's Bride; Or, A Woman's Vengeance by May Agnes Fleming
    "https://www.gutenberg.org/files/29219/29219-0.txt", #The first violin: A novel by Jessie Fothergill
    "https://www.gutenberg.org/files/76077/76077-0.txt", #Probation : a novel by Jessie Fothergill
    "https://www.gutenberg.org/files/69428/69428-0.txt", #The Wellfields: A novel. Vol. 1 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/files/69498/69498-0.txt", #The Wellfields: A novel. Vol. 2 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/files/69489/69489-0.txt", #The Wellfields: A novel. Vol. 3 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/files/75051/75051-0.txt", #Borderland : a country-town chronicle by Jessie Fothergill
    "https://www.gutenberg.org/files/76215/76215-0.txt", #Oriole's daughter, a novel, Volume 1 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/files/76220/76220-0.txt", #Oriole's daughter, a novel, Volume 2 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/files/76769/76769-0.txt", #Oriole's daughter, a novel, Volume 3 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/files/74380/74380-0.txt", #Concerning Isabel Carnaby by Ellen Thorneycroft Fowler
    "https://www.gutenberg.org/files/52243/52243-0.txt", #Daughters of Belgravia; vol. 1 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/files/52505/52505-0.txt", #Daughters of Belgravia; vol. 2 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/files/52606/52606-0.txt", #Daughters of Belgravia; vol. 3 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/files/14118/14118-0.txt", #Legend of Moulin Huet by Lizzie A. Freeth
    "https://www.gutenberg.org/files/73389/73389-0.txt", #Miss Con by Agnes Giberne
    "https://www.gutenberg.org/files/71978/71978-0.txt", #Old comrades by Agnes Giberne
    "https://www.gutenberg.org/files/74626/74626-0.txt", #Everybody's business by Agnes Giberne
    "https://www.gutenberg.org/files/70919/70919-0.txt", #Miles Murchison by Agnes Giberne
    "https://www.gutenberg.org/files/72933/72933-0.txt", #Miss Devereux, spinster by Agnes Giberne
    "https://www.gutenberg.org/files/73910/73910-0.txt", #The Andersons : Brother and sister by Agnes Giberne
    "https://www.gutenberg.org/files/75102/75102-0.txt", #Nigel Browning by Agnes Giberne
    "https://www.gutenberg.org/files/78624/78624-0.txt", #Life-tangles : or, The journal of Rhoda Frith by Agnes Giberne
    "https://www.gutenberg.org/files/73596/73596-0.txt", #The old house in the city : Or, not forsaken by Agnes Giberne
    "https://www.gutenberg.org/files/70740/70740-0.txt", #The Dalrymples by Agnes Giberne
    "https://www.gutenberg.org/files/76696/76696-0.txt", #Little Eyebright and her pund o' care by Agnes Giberne
    "https://www.gutenberg.org/files/71192/71192-0.txt", #Five thousand pounds by Agnes Giberne
    "https://www.gutenberg.org/files/78795/78795-0.txt", #Number Three, Winifred Place by Agnes Giberne
    "https://www.gutenberg.org/files/71132/71132-0.txt", #A quiet valley by Agnes Giberne
    "https://www.gutenberg.org/files/76528/76528-0.txt", #Miss Primrose by Agnes Giberne
    "https://www.gutenberg.org/files/71133/71133-0.txt", #Won at last : or, Mrs. Briscoe's nephews by Agnes Giberne
    "https://www.gutenberg.org/files/73955/73955-0.txt", #Marigold's decision by Agnes Giberne
    "https://www.gutenberg.org/files/73528/73528-0.txt", #Ready, aye ready! by Agnes Giberne
    "https://www.gutenberg.org/files/70292/70292-0.txt", #Least said, soonest mended by Agnes Giberne
    "https://www.gutenberg.org/files/71381/71381-0.txt", #Daisy of "Old Meadow." by Agnes Giberne
    "https://www.gutenberg.org/files/78805/78805-0.txt", #Willie and Lucy abroad by Agnes Giberne
    "https://www.gutenberg.org/files/18991/18991-0.txt", #The Late Miss Hollingford by Rosa M. Gilbert
    "https://www.gutenberg.org/files/15538/15538-0.txt", #Hetty Gray; or, Nobody's bairn by Rosa M. Gilbert
    "https://www.gutenberg.org/files/77023/77023-0.txt", #Stick to the raft by Mrs. George Gladstone
    "https://www.gutenberg.org/files/76233/76233-0.txt", #Waiting for sailing orders : Fisher-life at the Land's End. by Gladstone
    "https://www.gutenberg.org/files/77762/77762-0.txt", #Tom Gillies : the knots he tied and untied by Mrs. George Gladstone
    "https://www.gutenberg.org/files/71753/71753-0.txt", #College girls by Abbe Carter Goodloe
    "https://www.gutenberg.org/files/26186/26186-0.txt", #When the Birds Begin to Sing by Winifred Graham
    "https://www.gutenberg.org/files/8676/8676-0.txt",   #The Heavenly Twins by Sarah Grand
    "https://www.gutenberg.org/files/28088/28088-0.txt", #The Beth Book by Sarah Grand
    "https://www.gutenberg.org/files/6855/6855-0.txt",   #Ideala by Sarah Grand
    "https://www.gutenberg.org/files/66280/66280-0.txt", #An Uncrowned King: A Romance of High Politics by Sydney C. Grier
    "https://www.gutenberg.org/files/66115/66115-0.txt", #His Excellency's English Governess by Sydney C. Grier
    "https://www.gutenberg.org/files/66325/66325-0.txt", #A Crowned Queen: The Romance of a Minister of State by Sydney C. Grier
    "https://www.gutenberg.org/files/78044/78044-0.txt", #Claribel : or, Rest at last by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/79640/79640-0.txt", #Myra Sherwood's cross, and how she bore it by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76596/76596-0.txt", #Winifred : or, An English maiden in the seventeenth century by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77348/77348-0.txt", #The sign of the cross : or, Edah Champlin by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/71876/71876-0.txt", #The Fairchilds : or, "Do what you can" by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/79094/79094-0.txt", #Kitty Maynard : or, "To obey is better than sacrifice." by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/72426/72426-0.txt", #Lady Rosamond's book : or, Dawnings of light by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/72826/72826-0.txt", #The foster-sisters : A story in the days of Wesley and Whitfield by Guernsey
    "https://www.gutenberg.org/files/77220/77220-0.txt", #Tabby's travels : or the holiday adventures of a kitten by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/75471/75471-0.txt", #Rhoda's education : or, Too much of a good thing. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/73099/73099-0.txt", #The hidden treasure : or, Found at last by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/72722/72722-0.txt", #Loveday's history : A tale of many changes by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/74888/74888-0.txt", #No talent, and Phil's pansies by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77161/77161-0.txt", #Sophie Kennedy's experience : or, The stepmother by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76970/76970-0.txt", #The orphan nieces : or, Duty and inclination by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/71244/71244-0.txt", #Nelly : or, The best inheritance. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77799/77799-0.txt", #The mission-box : or, Doing good and getting good by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76918/76918-0.txt", #Lady Betty's governess : or, The Corbet chronicles by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76232/76232-0.txt", #Abbey : or, Taking it easy by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/74189/74189-0.txt", #Guy Falconer : or, The chronicles of the old Moat House by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/71950/71950-0.txt", #The red plant by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76760/76760-0.txt", #On the mountain : or, Lost and found by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/74849/74849-0.txt", #The Christmas earnings : Or, Ethel Fletcher's temptation by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/75191/75191-0.txt", #Opposite neighbours : or, The two lives, and their end by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77450/77450-0.txt", #Upward and onward : or, The history of Rob. Merritt by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/76453/76453-0.txt", #Through unknown ways : An Old-World story by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/75954/75954-0.txt", #The Widow Davis and the young milliners : A story for young ladies by Guernsey
    "https://www.gutenberg.org/files/75576/75576-0.txt", #The old Stanfield house : or, The sin of covetousness by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/79054/79054-0.txt", #Oldham : or, Beside all waters by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/73365/73365-0.txt", #The Chevalier's daughter : or, An exile for the truth by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/71823/71823-0.txt", #Percy's holidays : or, borrowing trouble. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/75338/75338-0.txt", #The heiress of McGregor : or, Living for self by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/72021/72021-0.txt", #The dark night : or, The fear of man bringeth a snare by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77998/77998-0.txt", #Homes made and marred : a book for working men and their wives. by Guernsey
    "https://www.gutenberg.org/files/75955/75955-0.txt", #Lolla : or,The sin of greediness by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77219/77219-0.txt", #Kitty's Christmas tree : or, the net of the flatterer by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/74876/74876-0.txt", #Lady Lucy's secret : or, the gold thimble by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/77449/77449-0.txt", #Ethel's trial : in becoming a missionary by Lucy Ellen Guernsey
    "https://www.gutenberg.org/files/74428/74428-0.txt", #Straight forward; or, walking in the light : a story for school girls of all…
    "https://www.gutenberg.org/files/13314/13314-0.txt", #Barford Abbey, a Novel: In a Series of Letters by Mrs. Gunning
    "https://www.gutenberg.org/files/28074/28074-0.txt", #The Buccaneer: A Tale by Mrs. S. C. Hall
    "https://www.gutenberg.org/files/50078/50078-0.txt", #The Forlorn Hope: A Tale of Old Chelsea by Mrs. S. C. Hall
    "https://www.gutenberg.org/files/43743/43743-0.txt", #Munster Village by Lady Mary Hamilton
    "https://www.gutenberg.org/files/36880/36880-0.txt", #Niece Catherine by Mary Hampden
    "https://www.gutenberg.org/files/12476/12476-0.txt", #Ships that pass in the night by Beatrice Harraden
    "https://www.gutenberg.org/files/37296/37296-0.txt", #Samboe; or, The African Boy by Mary Ann Hedge
    "https://www.gutenberg.org/files/78540/78540-0.txt", #A visit to the elephant by Mary Ann Hedge
    "https://www.gutenberg.org/files/75351/75351-0.txt", #Won over : The story of a boy's life by Nellie Hellis
    "https://www.gutenberg.org/files/74581/74581-0.txt", #Left with a trust by Nellie Hellis
    "https://www.gutenberg.org/files/76454/76454-0.txt", #Little King Davie : or, "Kings and priests unto God" by Nellie Hellis
    "https://www.gutenberg.org/files/15982/15982-0.txt", #Woman As She Should Be; Or, Agnes Wiltshire by Mary E. Herbert
    "https://www.gutenberg.org/files/19936/19936-0.txt", #Willie the Waif by Minie Herbert
    "https://www.gutenberg.org/files/21975/21975-0.txt", #The Barbadoes Girl: A Tale for Young People by Mrs. Hofland
    "https://www.gutenberg.org/files/19702/19702-0.txt", #The Rector of St. Mark's by Mary Jane Holmes
    "https://www.gutenberg.org/files/15321/15321-0.txt", #Tracy Park: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/15275/15275-0.txt", #Bessie's Fortune: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/12835/12835-0.txt", #'Lena Rivers by Mary Jane Holmes
    "https://www.gutenberg.org/files/40702/40702-0.txt", #Gretchen: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/12104/12104-0.txt", #Ethelyn's Mistake by Mary Jane Holmes
    "https://www.gutenberg.org/files/13878/13878-0.txt", #The English Orphans; Or, A Home in the New World by Mary Jane Holmes
    "https://www.gutenberg.org/files/14089/14089-0.txt", #Homestead on the Hillside by Mary Jane Holmes
    "https://www.gutenberg.org/files/15607/15607-0.txt", #Family Pride; Or, Purified by Suffering by Mary Jane Holmes
    "https://www.gutenberg.org/files/70808/70808-0.txt", #Edith Lyle : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/4721/4721-0.txt",   #Darkness and Daylight: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/11280/11280-0.txt", #Maggie Miller: The Story of Old Hagar's Secret by Mary Jane Holmes
    "https://www.gutenberg.org/files/70234/70234-0.txt", #Hugh Worthington : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/3619/3619-0.txt",   #Cousin Maude by Mary Jane Holmes
    "https://www.gutenberg.org/files/6352/6352-0.txt",   #Dora Deane; Or, The East India Uncle by Mary Jane Holmes
    "https://www.gutenberg.org/files/69785/69785-0.txt", #West Lawn, and The rector of St. Mark's by Mary Jane Holmes
    "https://www.gutenberg.org/files/69870/69870-0.txt", #Rose Mather: A tale by Mary Jane Holmes
    "https://www.gutenberg.org/files/37476/37476-0.txt", #Jessie Graham by Mary Jane Holmes
    "https://www.gutenberg.org/files/16150/16150-0.txt", #Miss McDonald by Mary Jane Holmes
    "https://www.gutenberg.org/files/37467/37467-0.txt", #Daisy Thornton by Mary Jane Holmes
    "https://www.gutenberg.org/files/70870/70870-0.txt", #Marian Grey : or, The heiress of Redstone Hall by Mary Jane Holmes
    "https://www.gutenberg.org/files/74902/74902-0.txt", #Madeline by Mary Jane Holmes
    "https://www.gutenberg.org/files/70473/70473-0.txt", #Forrest House : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/70474/70474-0.txt", #Queenie Hetherton by Mary Jane Holmes
    "https://www.gutenberg.org/files/70163/70163-0.txt", #Millbank; or, Roger Irving's ward. A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/70883/70883-0.txt", #Doctor Hathern's daughters : A story of Virginia, in four parts by Holmes
    "https://www.gutenberg.org/files/70986/70986-0.txt", #Mildred : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/79070/79070-0.txt", #Meadow Brook by Mary Jane Holmes
    "https://www.gutenberg.org/files/69954/69954-0.txt", #The Cameron pride; or, purified by suffering : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/70021/70021-0.txt", #Edna Browning; or, the Leighton homestead. A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/70185/70185-0.txt", #Chateau d'Or, Norah, and Kitty Craig by Mary Jane Holmes
    "https://www.gutenberg.org/files/75309/75309-0.txt", #Paul Ralston : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/files/70966/70966-0.txt", #The Tracy diamonds by Mary Jane Holmes
    "https://www.gutenberg.org/files/70191/70191-0.txt", #Glen's Creek by Mary Jane Holmes
    "https://www.gutenberg.org/files/28040/28040-0.txt", #Robin Tremayne by Emily Sarah Holt
    "https://www.gutenberg.org/files/23276/23276-0.txt", #The White Rose of Langley by Emily Sarah Holt
    "https://www.gutenberg.org/files/25834/25834-0.txt", #It Might Have Been: The Story of the Gunpowder Plot by Emily Sarah Holt
    "https://www.gutenberg.org/files/23766/23766-0.txt", #Out in the Forty-Five by Emily Sarah Holt
    "https://www.gutenberg.org/files/25691/25691-0.txt", #Joyce Morrell's Harvest by Emily Sarah Holt
    "https://www.gutenberg.org/files/21235/21235-0.txt", #The Maidens' Lodge; or, None of Self and All of Thee by Emily Sarah Holt
    "https://www.gutenberg.org/files/27958/27958-0.txt", #In Convent Walls by Emily Sarah Holt
    "https://www.gutenberg.org/files/27962/27962-0.txt", #One Snowy Night by Emily Sarah Holt
    "https://www.gutenberg.org/files/22942/22942-0.txt", #Clare Avery: A Story of the Spanish Armada by Emily Sarah Holt
    "https://www.gutenberg.org/files/23120/23120-0.txt", #The King's Daughters by Emily Sarah Holt
    "https://www.gutenberg.org/files/23623/23623-0.txt", #The White Lady of Hazelwood: A Tale of the Fourteenth Century by Emily Sarah Holt
    "https://www.gutenberg.org/files/44463/44463-0.txt", #Red and White: A Tale of the Wars of the Roses by Emily Sarah Holt
    "https://www.gutenberg.org/files/23187/23187-0.txt", #Mistress Margery by Emily Sarah Holt
    "https://www.gutenberg.org/files/23122/23122-0.txt", #The Well in the Desert by Emily Sarah Holt
    "https://www.gutenberg.org/files/44464/44464-0.txt", #Under One Sceptre, or Mortimer's Mission: The Story of the Lord of the Marches
    "https://www.gutenberg.org/files/24085/24085-0.txt", #Earl Hubert's Daughter by Emily Sarah Holt
    "https://www.gutenberg.org/files/44115/44115-0.txt", #Lady Sybil's Choice: A Tale of the Crusades by Emily Sarah Holt
    "https://www.gutenberg.org/files/23119/23119-0.txt", #A Forgotten Hero; Or, Not for Him by Emily Sarah Holt
    "https://www.gutenberg.org/files/23121/23121-0.txt", #Our Little Lady by Emily Sarah Holt
    "https://www.gutenberg.org/files/24105/24105-0.txt", #For the Master's Sake: A Story of the Days of Queen Mary by Emily Sarah Holt
    "https://www.gutenberg.org/files/21234/21234-0.txt", #The Gold that Glitters by Emily Sarah Holt
    "https://www.gutenberg.org/files/69096/69096-0.txt", #Ashcliffe Hall: A tale of the last century by Emily Sarah Holt
    "https://www.gutenberg.org/files/21233/21233-0.txt", #"All's Well"; or, Alice's Victory by Emily Sarah Holt
    "https://www.gutenberg.org/files/72560/72560-0.txt", #Sink or swim? : a novel; vol. 1/3 by Mrs. Houstoun
    "https://www.gutenberg.org/files/72561/72561-0.txt", #Sink or swim? : a novel; vol. 2/3 by Mrs. Houstoun
    "https://www.gutenberg.org/files/72562/72562-0.txt", #Sink or swim? : a novel; vol. 3/3 by Mrs. Houstoun
    "https://www.gutenberg.org/files/64405/64405-0.txt", #Lady Maclairn, the victim of villany : A novel, volume 1 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/files/71165/71165-0.txt", #Lady Maclairn, the victim of villany : A novel, volume 2 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/files/71396/71396-0.txt", #Lady Maclairn, the victim of villany : A novel, volume 3 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/files/71673/71673-0.txt", #Lady Maclairn, the victim of villany : A novel, volume 4 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/files/73786/73786-0.txt", #Mabel Wynn : or, "Those boys" by Faye Huntington
    "https://www.gutenberg.org/files/12303/12303-0.txt", #Fated to Be Free: A Novel by Jean Ingelow
    "https://www.gutenberg.org/files/22002/22002-0.txt", #A Simple Story by Mrs. Inchbald
    "https://www.gutenberg.org/files/3787/3787-0.txt",   #Nature and Art by Mrs. Inchbald
    "https://www.gutenberg.org/files/70138/70138-0.txt", #Wanderings of a beauty : A tale of the real and the ideal by Mrs. Edwin James
    "https://www.gutenberg.org/files/37908/37908-0.txt", #Adeline Mowbray; or, The Mother and Daughter by Amelia Opie
    "https://www.gutenberg.org/files/35294/35294-0.txt", #A Wife's Duty: A Tale by Amelia Opie
    "https://www.gutenberg.org/files/40180/40180-0.txt", #A Woman's Love by Amelia Opie
    "https://www.gutenberg.org/files/49621/49621-0.txt", #The Father and Daughter: A Tale, in Prose by Amelia Opie
    "https://www.gutenberg.org/files/68607/68607-0.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 1
    "https://www.gutenberg.org/files/68608/68608-0.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 2
    "https://www.gutenberg.org/files/72264/72264-0.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 3
    "https://www.gutenberg.org/files/72343/72343-0.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 4
    "https://www.gutenberg.org/files/74536/74536-0.txt", #William Sedley : or, the evil day deferred by Mary Ann Kilner
    "https://www.gutenberg.org/files/29725/29725-0.txt", #The Fairchild Family by Mary Martha Sherwood
    "https://www.gutenberg.org/files/12315/12315-0.txt", #Shanty the Blacksmith; a Tale of Other Times by Mary Martha Sherwood
    "https://www.gutenberg.org/files/34181/72343-0.txt", #Irene Iddesleigh by Amanda McKittrick Ros
    "https://www.gutenberg.org/files/18049/18049-0.txt", #The Diary of an Ennuyée by Mrs. Jameson
    "https://www.gutenberg.org/files/17681/17681-0.txt", #Lippa : a novel by Beatrice Kemp
    "https://www.gutenberg.org/files/68754/68754-0.txt", #Glenarvon, Volume 1 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/files/68773/68773-0.txt", #Glenarvon, Volume 2 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/files/68776/68776-0.txt", #Glenarvon, Volume 3 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/files/58443/58443-0.txt", #Grania, The Story of an Island (Complete) by Emily Lawless
    "https://www.gutenberg.org/files/21797/21797-0.txt", #A sailor's lass by Emma Leslie
    "https://www.gutenberg.org/files/19136/19136-0.txt", #Hayslope Grange: A Tale of the Civil War by Emma Leslie
    "https://www.gutenberg.org/files/20307/20307-0.txt", #Kate's ordeal by Emma Leslie
    "https://www.gutenberg.org/files/61457/61457-0.txt", #Charley's Log: A Story of Schoolboy Life by Emma Leslie
    "https://www.gutenberg.org/files/74190/74190-0.txt", #The seed she sowed : A tale of the great dock strike. by Emma Leslie
    "https://www.gutenberg.org/files/76694/76694-0.txt", #Hidden seed : or A year in a girl's life by Emma Leslie
    "https://www.gutenberg.org/files/73829/73829-0.txt", #Elsie's scholarship : and why she surrendered it by Emma Leslie
    "https://www.gutenberg.org/files/48742/48742-0.txt", #The Missionary: An Indian Tale; vol. I by Lady Sydney Morgan
    "https://www.gutenberg.org/files/48743/48743-0.txt", #The Missionary: An Indian Tale; vol. II by Lady Sydney Morgan
    "https://www.gutenberg.org/files/48744/48744-0.txt", #The Missionary: An Indian Tale; vol. III by Lady Sydney Morgan
    "https://www.gutenberg.org/files/54683/54683-0.txt", #The Wild Irish Girl: A National Tale by Lady Sydney Morgan
    "https://www.gutenberg.org/files/21443/21443-0.txt", #Vesty of the Basins by Sarah Pratt McLean Greene
    "https://www.gutenberg.org/files/19708/19708-0.txt", #Cape Cod Folks by Sarah Pratt McLean Greene
    "https://www.gutenberg.org/files/26050/26050-0.txt", #A Description of Millenium Hall by Sarah Scott
    "https://www.gutenberg.org/files/74636/74636-0.txt", #A daughter of strife by Jane Helen Findlater
    "https://www.gutenberg.org/files/37218/37218-0.txt", #Olinda's Adventures: or the Amours of a Young Lady by Catharine Trotter
    "https://www.gutenberg.org/files/31869/31869-0.txt", #The Lamplighter by Maria S. Cummins
    "https://www.gutenberg.org/files/12431/12431-0.txt", #The Coquette, or, The History of Eliza Wharton by Hannah Webster Foster
    "https://www.gutenberg.org/files/55558/55558-0.txt", #The Boarding School; Lessons of a Preceptress to Her Pupils by Foster
    "https://www.gutenberg.org/files/74683/74683-0.txt", #A dangerous friend : or, Tom's three months in London. by Emma Leslie
    "https://www.gutenberg.org/files/73098/73098-0.txt", #A gypsy against her will : or, Worth her weight in gold by Emma Leslie
    "https://www.gutenberg.org/files/74703/74703-0.txt", #Milly's errand : or, Saved to save by Emma Leslie
    "https://www.gutenberg.org/files/71477/71477-0.txt", #Brave Bessie Westland : A story of Quaker persecution by Emma Leslie
    "https://www.gutenberg.org/files/73792/73792-0.txt", #Eric, a waif : A story of last century by Emma Leslie
    "https://www.gutenberg.org/files/35526/35526-0.txt", #Cora and The Doctor; or, Revelations of A Physician's Wife by Madeline Leslie
    "https://www.gutenberg.org/files/23683/23683-0.txt", #Bertie's Home; or, the Way to be Happy by Madeline Leslie
    "https://www.gutenberg.org/files/33811/33811-0.txt", #The Pearl of Love; or, Josey's Gift by Madeline Leslie
    "https://www.gutenberg.org/files/28682/28682-0.txt", #Minnie's Pet Cat by Madeline Leslie
    "https://www.gutenberg.org/files/26619/26619-0.txt", #Minnie's Pet Lamb by Madeline Leslie
    "https://www.gutenberg.org/files/26618/26618-0.txt", #Minnie's Pet Monkey by Madeline Leslie
    "https://www.gutenberg.org/files/33517/33517-0.txt", #Little Frankie on a Journey by Madeline Leslie
    "https://www.gutenberg.org/files/26497/26497-0.txt", #Bertie and the Gardeners; or, The Way to be Happy by Madeline Leslie
    "https://www.gutenberg.org/files/33521/33521-0.txt", #Little Frankie at His Plays by Madeline Leslie
    "https://www.gutenberg.org/files/78964/78964-0.txt", #Lazy Robert; or, The Colonel's servant by Madeline Leslie
    "https://www.gutenberg.org/files/73213/73213-0.txt", #Ida's new shoes by Madeline Leslie
    "https://www.gutenberg.org/files/34830/34830-0.txt", #Little Frankie and his Mother by Madeline Leslie
    "https://www.gutenberg.org/files/70168/70168-0.txt", #Up the ladder; or, striving and thriving by Madeline Leslie
    "https://www.gutenberg.org/files/33522/33522-0.txt", #Little Frankie and His Cousin by Madeline Leslie
    "https://www.gutenberg.org/files/25201/25201-0.txt", #The Lost Kitty by Madeline Leslie
    "https://www.gutenberg.org/files/26617/26617-0.txt", #Minnie's Pet Parrot by Madeline Leslie
    "https://www.gutenberg.org/files/26620/26620-0.txt", #Minnie's Pet Horse by Madeline Leslie
    "https://www.gutenberg.org/files/72280/72280-0.txt", #Gem of neatness : Or, the cousins by Madeline Leslie
    "https://www.gutenberg.org/files/33775/33775-0.txt", #Little Robins Learning to Fly by Madeline Leslie
    "https://www.gutenberg.org/files/26616/26616-0.txt", #Minnie's Pet Dog by Madeline Leslie
    "https://www.gutenberg.org/files/78578/78578-0.txt", #The load of chips by Madeline Leslie
    "https://www.gutenberg.org/files/78705/78705-0.txt", #Out of the depths : or, The Rector's trial by Madeline Leslie
    "https://www.gutenberg.org/files/77089/77089-0.txt", #Stopping the leak by Madeline Leslie
    "https://www.gutenberg.org/files/69973/69973-0.txt", #Ingleside; or, Without Christ and with Him by Madeline Leslie
    "https://www.gutenberg.org/files/43390/43390-0.txt", #The Factory Boy by Madeline Leslie
    "https://www.gutenberg.org/files/71822/71822-0.txt", #The pearl of charity : or, the chain and seals. by Madeline Leslie
    "https://www.gutenberg.org/files/35746/35746-0.txt", #The Pearl of Peace; or, The Little Peacemaker by Madeline Leslie
    "https://www.gutenberg.org/files/74051/74051-0.txt", #The chest of tools by Madeline Leslie
    "https://www.gutenberg.org/files/33523/33523-0.txt", #Little Frankie at School by Madeline Leslie
    "https://www.gutenberg.org/files/35047/35047-0.txt", #Little Robins' Love One to Another by Madeline Leslie
    "https://www.gutenberg.org/files/77532/77532-0.txt", #Bessie and the squirrels by Madeline Leslie
    "https://www.gutenberg.org/files/73659/73659-0.txt", #Lily's birthday by Madeline Leslie
    "https://www.gutenberg.org/files/74545/74545-0.txt", #The golden rule by Madeline Leslie
    "https://www.gutenberg.org/files/70977/70977-0.txt", #Good for evil : or, Rose Cottage by Madeline Leslie
    "https://www.gutenberg.org/files/72640/72640-0.txt", #The pearl of patience : Or, Maurice, and Kitty Maynard by Madeline Leslie
    "https://www.gutenberg.org/files/71493/71493-0.txt", #Diligent Dick : or, the young farmer by Madeline Leslie
    "https://www.gutenberg.org/files/72019/72019-0.txt", #Frankie's dog Tony by Madeline Leslie
    "https://www.gutenberg.org/files/73637/73637-0.txt", #White and black lies : Or, truth better than falsehood by Madeline Leslie
    "https://www.gutenberg.org/files/76354/76354-0.txt", #The breach of trust : or, The professor and possessor of piety by Madeline Leslie
    "https://www.gutenberg.org/files/71245/71245-0.txt", #The new buggy by Madeline Leslie
    "https://www.gutenberg.org/files/57447/57447-0.txt", #The Romance of a Shop by Amy Levy
    "https://www.gutenberg.org/files/74419/74419-0.txt", #Reuben Sachs : a sketch by Amy Levy
    "https://www.gutenberg.org/files/59990/59990-0.txt", #Miss Meredith by Amy Levy
    "https://www.gutenberg.org/files/68274/68274-0.txt", #Neva's three lovers: a novel by Harriet Lewis
    "https://www.gutenberg.org/files/68439/68439-0.txt", #Neva's choice by Harriet Lewis
    "https://www.gutenberg.org/files/56426/56426-0.txt", #The Mummy! A Tale of the Twenty-Second Century by Mrs. Loudon
    "https://www.gutenberg.org/files/44018/44018-0.txt", #First Love: A Novel. Vol. 1 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/files/56566/56566-0.txt", #First Love: A Novel. Vol. 2 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/files/56935/56935-0.txt", #First Love: A Novel. Vol. 3 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/files/35769/35769-0.txt", #Dilemmas of Pride, (Vol 1 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/files/35057/35057-0.txt", #Dilemmas of Pride, (Vol 2 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/files/35058/35058-0.txt", #Dilemmas of Pride, (Vol 3 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/files/2007/2007-0.txt",   #We Two: A Novel by Edna Lyall
    "https://www.gutenberg.org/files/54100/54100-0.txt", #Wayfaring Men: A Novel by Edna Lyall
    "https://www.gutenberg.org/files/55825/55825-0.txt", #A Hardy Norseman by Edna Lyall
    "https://www.gutenberg.org/files/1273/1273-0.txt",   #The Autobiography of a Slander by Edna Lyall
    "https://www.gutenberg.org/files/1665/1665-0.txt",   #Derrick Vaughan, Novelist by Edna Lyall
    "https://www.gutenberg.org/files/78660/78660-0.txt", #Knight-errant by Edna Lyall
    "https://www.gutenberg.org/files/78456/78456-0.txt", #Donovan, Volume 1 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/files/78457/78457-0.txt", #Donovan, Volume 2 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/files/78458/78458-0.txt", #Donovan, Volume 3 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/files/57072/57072-0.txt", #Autobiography of a Child by Hannah Lynch
    "https://www.gutenberg.org/files/65098/65098-0.txt", #Daughters of Men by Hannah Lynch
    "https://www.gutenberg.org/files/79755/79755-0.txt", #Twilight : A story of two villages by Annette Lyster
    "https://www.gutenberg.org/files/76620/76620-0.txt", #Mother's golden guineas by Annette Lyster
    "https://www.gutenberg.org/files/74427/74427-0.txt", #Clarice Egerton's life story : or, What she could by Annette Lyster
    "https://www.gutenberg.org/files/71699/71699-0.txt", #Ralph Trulock's Christmas Roses by Annette Lyster
    "https://www.gutenberg.org/files/71484/71484-0.txt", #Heedless Hetty by Annette Lyster
    "https://www.gutenberg.org/files/79549/79549-0.txt", #Mrs. Rule's foundlings by Annette Lyster
    "https://www.gutenberg.org/files/77248/77248-0.txt", #Fan's silken string by Annette Lyster
    "https://www.gutenberg.org/files/76173/76173-0.txt", #Footprints : A story of the snow by Annette Lyster
    "https://www.gutenberg.org/files/72020/72020-0.txt", #Janet's boys by Annette Lyster
    "https://www.gutenberg.org/files/73812/73812-0.txt", #The boy who never lost a chance by Annette Lyster
    "https://www.gutenberg.org/files/33055/33055-0.txt", #Her Season in Bath: A Story of Bygone Days by Emma Marshall
    "https://www.gutenberg.org/files/33257/33257-0.txt", #Under the Mendips: A Tale by Emma Marshall
    "https://www.gutenberg.org/files/25026/25026-0.txt", #Bristol Bells: A Story of the Eighteenth Century by Emma Marshall
    "https://www.gutenberg.org/files/62548/62548-0.txt", #No. XIII; or, The Story of the Lost Vestal by Emma Marshall
    "https://www.gutenberg.org/files/35455/35455-0.txt", #A Flight with the Swallows; Or, Little Dorothy's Dream by Emma Marshall
    "https://www.gutenberg.org/files/33465/33465-0.txt", #Little Miss Joy by Emma Marshall
    "https://www.gutenberg.org/files/23797/23797-0.txt", #A True Friend: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/files/31106/31106-0.txt", #Brooke's Daughter: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/files/31375/31375-0.txt", #Under False Pretences: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/files/30110/30110-0.txt", #Name and Fame: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/files/31984/31984-0.txt", #A Life Sentence: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/files/69984/69984-0.txt", #The mystery of Central Park : A novel by Nellie Bly
    "https://www.gutenberg.org/files/16144/16144-0.txt", #Harry by Fanny Wheeler Hart
    "https://www.gutenberg.org/files/56696/56696-0.txt", #Arqtiq: A Study of the Marvels at the North Pole by Anna Adolph
    "https://www.gutenberg.org/files/76289/76289-0.txt", #The breath of slander : or, Virtue triumphs by Ida Reade Allen
    "https://www.gutenberg.org/files/77537/77537-0.txt", #Heart to heart : or, A race for love by Ida Reade Allen
    "https://www.gutenberg.org/files/20525/20525-0.txt", #Isabel Leicester : a romance by Maude Alma
    "https://www.gutenberg.org/files/17913/17913-0.txt", #Clemence : the schoolmistress of Waveland by Retta B. Babcock
    "https://www.gutenberg.org/files/67809/67809-0.txt", #The Climbers by Lizzie Bates
    "https://www.gutenberg.org/files/67150/67150-0.txt", #"Bobbie", a Story of the Confederacy by Kate Langley Bosher
    "https://www.gutenberg.org/files/15244/15244-0.txt", #Lewie; Or, The Bended Twig by Sarah H. Bradford
    "https://www.gutenberg.org/files/54490/54490-0.txt", #Sweet Clover: A Romance of the White City by Clara Louise Burnham
    "https://www.gutenberg.org/files/36313/36313-0.txt", #Witch Winnie's Mystery, or The Old Oak Cabinet: The Story of a King's Daughter
    "https://www.gutenberg.org/files/34551/34551-0.txt", #Witch Winnie: The Story of a "King's Daughter" by Elizabeth W. Champney
    "https://www.gutenberg.org/files/10549/10549-0.txt", #A Romance of the Republic by Lydia Maria Child
    "https://www.gutenberg.org/files/9982/9982-0.txt",   #Philothea: A Grecian Romance by Lydia Maria Child
    "https://www.gutenberg.org/files/67918/67918-0.txt", #Little Pilgrim at Aunt Lou's by Ella Rodman Church
    "https://www.gutenberg.org/files/11723/11723-0.txt", #Among the Trees at Elmridge by Ella Rodman Church
    "https://www.gutenberg.org/files/11427/11427-0.txt", #A Grandmother's Recollections by Ella Rodman Church
    "https://www.gutenberg.org/files/33647/33647-0.txt", #Alida : or, Miscellaneous sketches of occurrences during the late American war…
    "https://www.gutenberg.org/files/67432/67432-0.txt", #An Experiment in Altruism by Margaret Pollock Sherwood
    "https://www.gutenberg.org/files/41917/41917-0.txt", #The Confounding of Camelia by Anne Douglas Sedgwick
    "https://www.gutenberg.org/files/42109/42109-0.txt", #The Dull Miss Archinard by Anne Douglas Sedgwick
    "https://www.gutenberg.org/files/18052/18052-0.txt", #Medoline Selwyn's Work by Mrs. J. J. Colter
    "https://www.gutenberg.org/files/31837/31837-0.txt", #Little Wolf: A Tale of the Western Frontier by Mary Ann Mann Cornelius
    "https://www.gutenberg.org/files/39709/39709-0.txt", #Mariposilla: A Novel by Mary Stewart Daggett
    "https://www.gutenberg.org/files/18478/18478-0.txt", #John Ward, Preacher by Margaret Wade Campbell Deland
    "https://www.gutenberg.org/files/53579/53579-0.txt", #The Wisdom of Fools by Margaret Wade Campbell Deland
    "https://www.gutenberg.org/files/34232/34232-0.txt", #From Kingdom to Colony by Mary Devereux
    "https://www.gutenberg.org/files/15402/15402-0.txt", #What Answer? by Anna E. Dickinson
    "https://www.gutenberg.org/files/68833/68833-0.txt", #The entertaining story of King Brondé, his Lily and his Rosebud by Abby Morton Diaz
    "https://www.gutenberg.org/files/764/764-0.txt",     #Hans Brinker; Or, The Silver Skates by Mary Mapes Dodge
    "https://www.gutenberg.org/files/28856/28856-0.txt", #Donald and Dorothy by Mary Mapes Dodge
    "https://www.gutenberg.org/files/8083/8083-0.txt",   #The Allis Family; or, Scenes of Western Life by Velda Allis Eddy
    "https://www.gutenberg.org/files/16741/16741-0.txt", #Aunt Phillis's Cabin; Or, Southern Life As It Is by Mary H. Eastman
    "https://www.gutenberg.org/files/18332/18332-0.txt", #The Harvest of Years by Martha Lewis Beckwith Ewell
    "https://www.gutenberg.org/files/34402/34402-0.txt", #Phases of an Inferior Planet by Ellen Anderson Gholson Glasgow
    "https://www.gutenberg.org/files/54708/54708-0.txt", #Camperdown; or, News from our neighbourhood by Mary Griffith
    "https://www.gutenberg.org/files/2385/2385-0.txt",   #Gala-Days by Gail Hamilton
    "https://www.gutenberg.org/files/54380/54380-0.txt", #A Battle of the Books, recorded by an unknown writer for the use of authors and…
    "https://www.gutenberg.org/files/17559/17559-0.txt", #On the Church Steps by Sarah C. Hallowell
    "https://www.gutenberg.org/files/79461/79461-0.txt", #Nora; vol. 1 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79462/79462-0.txt", #Nora; vol. 2 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79463/79463-0.txt", #Nora; vol. 3 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79388/79388-0.txt", #The two brothers; vol. 1 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79389/79389-0.txt", #The two brothers; vol. 2 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79390/79390-0.txt", #The two brothers; vol. 3 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/77990/77990-0.txt", #Violet Osborne, Volume 1 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/77991/77991-0.txt", #Violet Osborne, Volume 2 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/77992/77992-0.txt", #Violet Osborne, Volume 3 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79321/79321-0.txt", #Clare Abbey, volume 1 (of 2) : or, the trials of youth by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/79324/79324-0.txt", #Clare Abbey, volume 2 (of 2) : or, the trials of youth by Lady Emily Ponsonby
    "https://www.gutenberg.org/files/43529/43529-0.txt", #Secresy; or, Ruin on the Rock by E. Fenwick
    "https://www.gutenberg.org/files/43437/43437-0.txt", #Memoirs of Miss Sidney Biddulph by Frances Chamberlaine Sheridan
    "https://www.gutenberg.org/files/6086/6086-0.txt",   #The Scottish Chiefs by Jane Porter
    "https://www.gutenberg.org/files/6566/6566-0.txt",   #Thaddeus of Warsaw by Jane Porter
    "https://www.gutenberg.org/files/46570/46570-0.txt", #The Pastor's Fire-side Vol. 1 (of 4) by Jane Porter
    "https://www.gutenberg.org/files/46610/46610-0.txt", #The Pastor's Fire-side Vol. 2 (of 4) by Jane Porter
    "https://www.gutenberg.org/files/46637/46637-0.txt", #The Pastor's Fire-side Vol. 3 (of 4) by Jane Porter
    "https://www.gutenberg.org/files/46697/46697-0.txt", #The Pastor's Fire-side Vol. 4 (of 4) by Jane Porter
    "https://www.gutenberg.org/files/10848/10848-0.txt", #Natalie; Or, A Gem Among the Sea-Weeds by Emma V. Hallett
    "https://www.gutenberg.org/files/69466/69466-0.txt", #A few days in Athens by Frances Wright
    "https://www.gutenberg.org/files/3465/3465-0.txt",   #Under Two Flags by Ouida
    "https://www.gutenberg.org/files/51487/51487-0.txt", #Othmar by Ouida
    "https://www.gutenberg.org/files/7766/7766-0.txt",   #A Dog of Flanders by Ouida
    "https://www.gutenberg.org/files/39745/39745-0.txt", #Folle-Farine by Ouida
    "https://www.gutenberg.org/files/49305/49305-0.txt", #Princess Napraxine, Volume 1 (of 3) by Ouida
    "https://www.gutenberg.org/files/50836/50836-0.txt", #Princess Napraxine, Volume 2 (of 3) by Ouida
    "https://www.gutenberg.org/files/50849/50849-0.txt", #Princess Napraxine, Volume 3 (of 3) by Ouida
    "https://www.gutenberg.org/files/13912/13912-0.txt", #Bébée; Or, Two Little Wooden Shoes by Ouida
    "https://www.gutenberg.org/files/52135/52135-0.txt", #Wanda, Vol. 1 (of 3) by Ouida
    "https://www.gutenberg.org/files/52136/52136-0.txt", #Wanda, Vol. 2 (of 3) by Ouida
    "https://www.gutenberg.org/files/52137/52137-0.txt", #Wanda, Vol. 3 (of 3) by Ouida
    "https://www.gutenberg.org/files/69446/69446-0.txt", #The Massarenes by Ouida
    "https://www.gutenberg.org/files/79472/79472-0.txt", #In a winter city : A story of the day by Ouida
    "https://www.gutenberg.org/files/71730/71730-0.txt", #A Provence rose by Ouida
    "https://www.gutenberg.org/files/77040/77040-0.txt", #Le Selve by Ouida
    "https://www.gutenberg.org/files/73201/73201-0.txt", #An altruist by Ouida
    "https://www.gutenberg.org/files/42093/42093-0.txt", #Morag: A Tale of the Highlands of Scotland by Janet Milne Rae
    "https://www.gutenberg.org/files/12765/12765-0.txt", #Geordie's Tryst: A Tale of Scottish Life by Janet Milne Rae
    "https://www.gutenberg.org/files/16300/16300-0.txt", #The History of Emily Montague by Frances Brooke
    "https://www.gutenberg.org/files/19458/19458-0.txt", #The loyalists : an historical novel, Vol. 1-3 by Jane West
    "https://www.gutenberg.org/files/40405/40405-0.txt", #Mary Seaham: A Novel. Volume 1 of 3 by Mrs. Grey
    "https://www.gutenberg.org/files/40406/40406-0.txt", #Mary Seaham: A Novel. Volume 2 of 3 by Mrs. Grey
    "https://www.gutenberg.org/files/40407/40407-0.txt", #Mary Seaham: A Novel. Volume 3 of 3 by Mrs. Grey
    "https://www.gutenberg.org/files/49663/49663-0.txt", #Adonijah: A Tale of the Jewish Dispersion. by Jane Margaret Strickland
    "https://www.gutenberg.org/files/44262/44262-0.txt", #The Spanish brothers : A tale of the sixteenth century by Deborah Alcock
    "https://www.gutenberg.org/files/49782/49782-0.txt", #The Czar : A tale of the time of the first Napoleon by Deborah Alcock
    "https://www.gutenberg.org/files/49915/49915-0.txt", #By far Euphrates : A tale by Deborah Alcock
    "https://www.gutenberg.org/files/77324/77324-0.txt", #The dark year of Dundee : A tale of the Scottish Reformation by Deborah Alcock
    "https://www.gutenberg.org/files/77308/77308-0.txt", #Under the Southern Cross : A tale of the New World by Deborah Alcock
    "https://www.gutenberg.org/files/66602/66602-0.txt", #At the Queen's Mercy by Mabel Fuller Blodgett
    "https://www.gutenberg.org/files/29524/29524-0.txt", #The Masked Bridal by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/19259/19259-0.txt", #His Heart's Queen by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/14427/14427-0.txt", #True Love's Reward by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/14425/14425-0.txt", #Mona; Or, The Secret of a Royal Mirror by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/38006/38006-0.txt", #The Heatherford Fortune by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/50909/50909-0.txt", #The Golden Key; Or, A Heart's Silent Worship by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/70479/70479-0.txt", #Geoffrey's victory; or, the double deception by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/64559/64559-0.txt", #The Magic Cameo: A Love Story by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/70696/70696-0.txt", #Stella Rosevelt : A novel by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/76066/76066-0.txt", #Wedded by fate : or, Sister Angela by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/11269/11269-0.txt", #Virgie's Inheritance by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/70862/70862-0.txt", #Earle Wayne's nobility by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/70252/70252-0.txt", #Threads gathered up : A sequel to "Virgie's Inheritance" by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/71118/71118-0.txt", #Brownie's triumph by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/70837/70837-0.txt", #Thrice wedded, but only once a wife by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/files/43465/43465-0.txt", #The Kangaroo Hunters; Or, Adventures in the Bush by active 19th century Anne Bowman
    "https://www.gutenberg.org/files/4794/4794-0.txt",   #Dawn by Mrs. H. A. Adams

    


]
