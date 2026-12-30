"""

Completed 1000 book checkpoint, going to finish going through British literature lists and do a scope of American literature lists to more accurately represent broader women's published works as they existed in English. 
Will eventually transfer names, genre information, page count, pseudonyms, and other relevant pieces of information into a CSV file to look at the statistics and spread of the dataset as it stands now.


Note: editions published after 1899 were included on a case by case basis, meaning that I individually assessed original dates of publication as well as amendations made (if any) to determine whether or not the texts were authentic to the time period. 
The only books with dates after in the colophons are books that had their copyrights renewed without any additions to the actual text. 

In addition, I would like to preface with the fact that some authors, including Confederate sympathizers, have been included not because I agree with their viewpoints, but because they serve as valuable data points. 
"""
sources = [
    "https://www.gutenberg.org/cache/epub/1342/pg1342.txt",   #Pride and Prejudice by Jane Austen
    "https://www.gutenberg.org/cache/epub/3268/pg3268.txt",   #The Mysteries of Udolpho by Ann Ward Radcliffe
    "https://www.gutenberg.org/cache/epub/21839/pg21839.txt", #Sense and Sensibility by Jane Austen
    "https://www.gutenberg.org/cache/epub/121/pg121.txt",     #Northanger Abbey by Jane Austen
    "https://www.gutenberg.org/cache/epub/158/pg158.txt",     #Emma by Jane Austen
    "https://www.gutenberg.org/cache/epub/105/pg105.txt",     #Persuasion by Jane Austen
    "https://www.gutenberg.org/cache/epub/141/pg141.txt",     #Mansfield Park by Jane Austen
    "https://www.gutenberg.org/cache/epub/145/pg145.txt",     #Middlemarch by George Eliot
    "https://www.gutenberg.org/cache/epub/550/pg550.txt",     #Silas Marner by George Eliot
    "https://www.gutenberg.org/cache/epub/507/pg507.txt",     #Adam Bede by George Eliot
    "https://www.gutenberg.org/cache/epub/6688/pg6688.txt",   #The Mill on the Floss by George Eliot
    "https://www.gutenberg.org/cache/epub/7469/pg7469.txt",   #Daniel Deronda by George Eliot
    "https://www.gutenberg.org/cache/epub/24020/pg24020.txt", #Romola by George Eliot
    "https://www.gutenberg.org/cache/epub/969/pg969.txt",     #The Tenant of Wildfell Hall by Anne Brontë
    "https://www.gutenberg.org/cache/epub/767/pg767.txt",     #Agnes Grey by Anne Brontë
    "https://www.gutenberg.org/cache/epub/1028/pg1028.txt",   #The Professor by Charlotte Brontë
    "https://www.gutenberg.org/cache/epub/30486/pg30486.txt", #Shirley by Charlotte Brontë
    "https://www.gutenberg.org/cache/epub/9182/pg9182.txt",   #Villette by Charlotte Brontë
    "https://www.gutenberg.org/cache/epub/1260/pg1260.txt",   #Jane Eyre: An Autobiography by Charlotte Brontë
    "https://www.gutenberg.org/cache/epub/768/pg768.txt",     #Wuthering Heights by Emily Brontë
    "https://www.gutenberg.org/cache/epub/37106/pg37106.txt", #Little Women; Or, Meg, Jo, Beth, and Amy by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/28203/pg28203.txt", #Moods by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/41127/pg41127.txt", #Rose in Bloom by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/2787/pg2787.txt",   #An Old-Fashioned Girl by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/2726/pg2726.txt",   #Eight Cousins by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/2786/pg2786.txt",   #Jack and Jill by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/2788/pg2788.txt",   #Little Men: Life at Plumfield With Jo's Boys by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/3499/pg3499.txt",   #Jo's Boys by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/8677/pg8677.txt",   #Behind a Mask; or, a Woman's Power by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/3795/pg3795.txt",   #Under the Lilacs by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/8384/pg8384.txt",   #Pauline's Passion and Punishment by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/34920/pg34920.txt", #Silver Pitchers: and Independence, a Centennial Love Story by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/8694/pg8694.txt",   #The Abbot's Ghost, or Maurice Treherne's Temptation: A Christmas Story by Alcott
    "https://www.gutenberg.org/cache/epub/8188/pg8188.txt",   #The Mysterious Key and What It Opened by Louisa May Alcott
    "https://www.gutenberg.org/cache/epub/84/pg84.txt",       #Frankenstein; or, the modern prometheus by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/18247/pg18247.txt", #The Last Man by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/64329/pg64329.txt", #Falkner: A Novel by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/394/pg394.txt",     #Cranford by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/4276/pg4276.txt",   #North and South by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/2153/pg2153.txt",   #Mary Barton by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/4274/pg4274.txt",   #Wives and Daughters by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/4275/pg4275.txt",   #Ruth by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/2524/pg2524.txt",   #My Lady Ludlow by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/4537/pg4537.txt",   #Sylvia's Lovers — Complete by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/4268/pg4268.txt",   #Cousin Phillis by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/2522/pg2522.txt",   #A Dark Night's Work by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/7371/pg7371.txt",   #A Sicilian Romance by Ann Ward Radcliffe
    "https://www.gutenberg.org/cache/epub/64701/pg64701.txt", #The Romance of the Forest, interspersed with some pieces of poetry. by Radcliffe
    "https://www.gutenberg.org/cache/epub/66545/pg66545.txt", #The Heir of Mondolfo by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/31180/pg31180.txt", #Ellen Middleton—A Tale by Georgiana Fullerton
    "https://www.gutenberg.org/cache/epub/3322/pg3322.txt",   #East Lynne by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/15627/pg15627.txt", #Verner's Pride by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/34587/pg34587.txt", #Mrs. Halliburton's Troubles by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58188/pg58188.txt", #Oswald Cray: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/38832/pg38832.txt", #A Life's Secret: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/57875/pg57875.txt", #Anne Hereford: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58086/pg58086.txt", #Roland Yorke by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/36106/pg36106.txt", #Trevlyn Hold: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/42200/pg42200.txt", #The Shadow of Ashlydyat by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/9192/pg9192.txt",   #The Channings: A Story by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58582/pg58582.txt", #St. Martin's Eve: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58431/pg58431.txt", #Orville College: A Story by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/59144/pg59144.txt", #The Master of Greylands: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/39692/pg39692.txt", #Mildred Arkell: A Novel. Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/39377/pg39377.txt", #Mildred Arkell: A Novel. Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/39693/pg39693.txt", #Mildred Arkell: A Novel. Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/40418/pg40418.txt", #It May Be True, Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/39192/pg39192.txt", #It May Be True, Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/39193/pg39193.txt", #It May Be True, Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/38623/pg38623.txt", #The Story of Charles Strange: A Novel. Vol. 1 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/38624/pg38624.txt", #The Story of Charles Strange: A Novel. Vol. 2 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/38625/pg38625.txt", #The Story of Charles Strange: A Novel. Vol. 3 (of 3) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58345/pg58345.txt", #Within the Maze: A Novel, Vol. 1 (of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58346/pg58346.txt", #Within the Maze: A Novel, Vol. 2 (of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58046/pg58046.txt", #The Red Court Farm: A Novel (Vol. 1 of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58047/pg58047.txt", #The Red Court Farm: A Novel (Vol. 2 of 2) by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58774/pg58774.txt", #Court Netherleigh: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58288/pg58288.txt", #Bessy Rane: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/58701/pg58701.txt", #Edina: A Novel by Mrs. Henry Wood
    "https://www.gutenberg.org/cache/epub/22121/pg22121.txt", #Olive: A Novel by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/45975/pg45975.txt", #The Little Lame Prince and His Travelling Cloak by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/21767/pg21767.txt", #Agatha's Husband: A Novel by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/2351/pg2351.txt",   #John Halifax, Gentleman by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/13461/pg13461.txt", #Mistress and Maid: A Household Story by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/14708/pg14708.txt", #The Laurel Bush: An Old-Fashioned Love Story by Dinah Maria Mulock Craik
    "https://www.gutenberg.org/cache/epub/36157/pg36157.txt", #Daisy Burns (Volume 1) by Julia Kavanagh
    "https://www.gutenberg.org/cache/epub/36158/pg36158.txt", #Daisy Burns (Volume 2) by Julia Kavanagh
    "https://www.gutenberg.org/cache/epub/36160/pg36160.txt", #Rachel Gray: A Tale Founded on Fact by Julia Kavanagh
    "https://www.gutenberg.org/cache/epub/1952/pg1952.txt",   #The Yellow Wallpaper by Charlotte Perkins Gilman
    "https://www.gutenberg.org/cache/epub/6053/pg6053.txt",   #Evelina, Or, the History of a Young Lady's Entrance into the World by Fanny Burney
    "https://www.gutenberg.org/cache/epub/40619/pg40619.txt", #Camilla; or, A Picture of Youth by Fanny Burney
    "https://www.gutenberg.org/cache/epub/171/pg171.txt",     #Charlotte Temple by Mrs. Rowson
    "https://www.gutenberg.org/cache/epub/5182/pg5182.txt",   #The Old English Baron: a Gothic Story by Clara Reeve
    "https://www.gutenberg.org/cache/epub/23810/pg23810.txt", #At Fault by Kate Chopin
    "https://www.gutenberg.org/cache/epub/6346/pg6346.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 1 by Fanny Burney
    "https://www.gutenberg.org/cache/epub/7146/pg7146.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 2 by Fanny Burney
    "https://www.gutenberg.org/cache/epub/7152/pg7152.txt",   #Cecilia; Or, Memoirs of an Heiress — Volume 3 by Fanny Burney
    "https://www.gutenberg.org/cache/epub/37437/pg37437.txt", #The Wanderer; or, Female Difficulties (Volume 1 of 5) by Fanny Burney
    "https://www.gutenberg.org/cache/epub/37438/pg37438.txt", #The Wanderer; or, Female Difficulties (Volume 2 of 5) by Fanny Burney
    "https://www.gutenberg.org/cache/epub/37439/pg37439.txt", #The Wanderer; or, Female Difficulties (Volume 3 of 5) by Fanny Burney
    "https://www.gutenberg.org/cache/epub/37440/pg37440.txt", #The Wanderer; or, Female Difficulties (Volume 4 of 5) by Fanny Burney
    "https://www.gutenberg.org/cache/epub/37441/pg37441.txt", #The Wanderer; or, Female Difficulties (Volume 5 of 5) by Fanny Burney
    "https://www.gutenberg.org/cache/epub/40882/pg40882.txt", #Felix Holt, the Radical by George Eliot
    "https://www.gutenberg.org/cache/epub/2165/pg2165.txt",   #The Lifted Veil by George Eliot
    "https://www.gutenberg.org/cache/epub/2171/pg2171.txt",   #Brother Jacob by George Eliot
    "https://www.gutenberg.org/cache/epub/10762/pg10762.txt", #Impressions of Theophrastus Such by George Eliot
    "https://www.gutenberg.org/cache/epub/2547/pg2547.txt",   #Half a Life-Time Ago by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/11371/pg11371.txt", #The Moorland Cottage by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/2549/pg2549.txt",   #The Doom of the Griffiths by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/50054/pg50054.txt", #The Female Quixote; or, The Adventures of Arabella, v. 1-2 by Charlotte Lennox
    "https://www.gutenberg.org/cache/epub/45187/pg45187.txt", #The Household of Sir Thomas More by Anne Manning
    "https://www.gutenberg.org/cache/epub/61080/pg61080.txt", #Cherry & Violet: A Tale of the Great Plague by Anne Manning
    "https://www.gutenberg.org/cache/epub/51829/pg51829.txt", #The Old Chelsea Bun-House: A Tale of the Last Century by Anne Manning
    "https://www.gutenberg.org/cache/epub/49290/pg49290.txt", #The Year Nine: A Tale of the Tyrol by Anne Manning
    "https://www.gutenberg.org/cache/epub/42296/pg42296.txt", #The Duchess of Trajetto by Anne Manning
    "https://www.gutenberg.org/cache/epub/67612/pg67612.txt", #Love in Excess; or, the Fatal Enquiry by Eliza Fowler Haywood
    "https://www.gutenberg.org/cache/epub/46346/pg46346.txt", #The History of Miss Betsy Thoughtless by Eliza Fowler Haywood
    "https://www.gutenberg.org/cache/epub/10804/pg10804.txt", #The Fortunate Foundlings by Eliza Fowler Haywood
    "https://www.gutenberg.org/cache/epub/15455/pg15455.txt", #Life's Progress Through the Passions; Or, The Adventures of Natura by Haywood
    "https://www.gutenberg.org/cache/epub/1424/pg1424.txt",   #Castle Rackrent by Maria Edgeworth
    "https://www.gutenberg.org/cache/epub/1473/pg1473.txt",   #The Absentee by Maria Edgeworth
    "https://www.gutenberg.org/cache/epub/271/pg271.txt",     #Black Beauty : The autobiography of a horse by Anna Sewell
    "https://www.gutenberg.org/cache/epub/479/pg479.txt",     #Little Lord Fauntleroy by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/25810/pg25810.txt", #In Connection with the De Willoughby Claim by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/137/pg137.txt",     #Sara Crewe; Or, What Happened at Miss Minchin's Boarding School by Burnett
    "https://www.gutenberg.org/cache/epub/35300/pg35300.txt", #Louisiana by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/15651/pg15651.txt", #His Grace of Osmonde by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/1550/pg1550.txt",   #A Lady of Quality by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/9487/pg9487.txt",   #A Fair Barbarian by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/25726/pg25726.txt", #The pretty sister of José by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/25725/pg25725.txt", #That Lass O' Lowrie's by Frances Hodgson Burnett
    "https://www.gutenberg.org/cache/epub/25727/pg25727.txt", #Vagabondia by Frances Hodgson Burnett
    # Excluded because Love and Freindship [sic] by Jane Austen (Gutenberg 1212) was first published in 1922.
    "https://www.gutenberg.org/cache/epub/2521/pg2521.txt",   #Lizzie Leigh by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/2548/pg2548.txt",   #The Poor Clare by Elizabeth Cleghorn Gaskell
    "https://www.gutenberg.org/cache/epub/17780/pg17780.txt", #Scenes of Clerical Life by George Eliot
    "https://www.gutenberg.org/cache/epub/30273/pg30273.txt", #Tom and Maggie Tulliver by George Eliot
    "https://www.gutenberg.org/cache/epub/74643/pg74643.txt", #The Italian, Volume 1 (of 3) : or, the confessional of the Black Penitents
    "https://www.gutenberg.org/cache/epub/74640/pg74640.txt", #The Italian, Volume 2 (of 3) : or, the confessional of the Black Penitents
    "https://www.gutenberg.org/cache/epub/66749/pg66749.txt", #The Fortunes of Perkin Warbeck: a romance by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/63337/pg63337.txt", #Valperga Volume 1 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/63338/pg63338.txt", #Valperga Volume 2 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/63339/pg63339.txt", #Valperga Volume 3 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/64555/pg64555.txt", #Lodore, Vol. 1 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/64556/pg64556.txt", #Lodore, Vol. 2 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/64557/pg64557.txt", #Lodore, Vol. 3 (of 3) by Mary Wollstonecraft Shelley
    "https://www.gutenberg.org/cache/epub/35638/pg35638.txt", #Leonora by Maria Edgeworth
    "https://www.gutenberg.org/cache/epub/2129/pg2129.txt",   #Murad the Unlucky, and Other Tales by Maria Edgeworth
    "https://www.gutenberg.org/cache/epub/62219/pg62219.txt", #The Day of Small Things by Anne Manning
    "https://www.gutenberg.org/cache/epub/51557/pg51557.txt", #The Colloquies of Edward Osborne, Citizen and Clothworker of London by Anne Manning
    "https://www.gutenberg.org/cache/epub/35548/pg35548.txt", #Doctor Cupid: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/cache/epub/12304/pg12304.txt", #Nancy: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/cache/epub/45178/pg45178.txt", #Red as a Rose is She: A Novel by Rhoda Broughton
    "https://www.gutenberg.org/cache/epub/34428/pg34428.txt", #Alas! A Novel by Rhoda Broughton
    "https://www.gutenberg.org/cache/epub/18459/pg18459.txt", #Dainty's Cruel Rivals; Or, The Fatal Birthday by Mrs. Alex. McVeigh Miller
    "https://www.gutenberg.org/cache/epub/7184/pg7184.txt",   #A Heart-Song of To-day (Disturbed by Fire from the 'Unruly Member'): A Novel
    "https://www.gutenberg.org/cache/epub/23789/pg23789.txt", #Cruel as the grave by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/42283/pg42283.txt", #The San Rosario Ranch by Maud Howe Elliott
    "https://www.gutenberg.org/cache/epub/3823/pg3823.txt",   #Thelma by Marie Corelli
    "https://www.gutenberg.org/cache/epub/42332/pg42332.txt", #The Sorrows of Satan by Marie Corelli
    "https://www.gutenberg.org/cache/epub/4360/pg4360.txt",   #Vendetta: A Story of One Forgotten by Marie Corelli
    "https://www.gutenberg.org/cache/epub/4394/pg4394.txt",   #A Romance of Two Worlds: A Novel by Marie Corelli
    "https://www.gutenberg.org/cache/epub/53097/pg53097.txt", #The Murder of Delicia by Marie Corelli
    "https://www.gutenberg.org/cache/epub/5114/pg5114.txt",   #Ardath: The Story of a Dead Self by Marie Corelli
    "https://www.gutenberg.org/cache/epub/68771/pg68771.txt", #The soul of Lilith by Marie Corelli
    "https://www.gutenberg.org/cache/epub/5079/pg5079.txt",   #Ziska: The Problem of a Wicked Soul by Marie Corelli
    "https://www.gutenberg.org/cache/epub/49806/pg49806.txt", #Addie's Husband; or, Through clouds to sunshine by Mrs. Gordon Smythies
    "https://www.gutenberg.org/cache/epub/36360/pg36360.txt", #Faithful Margaret: A Novel by Mrs. J. M. Simpson
    "https://www.gutenberg.org/cache/epub/76634/pg76634.txt", #Lillian's vow : or, The mystery of Raleigh House by Mrs. E. Burke Collins
    "https://www.gutenberg.org/cache/epub/76981/pg76981.txt", #Saved from herself : or, On the edge of doom by Adelaide Stirling
    "https://www.gutenberg.org/cache/epub/26259/pg26259.txt", #Her mother's secret by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/15774/pg15774.txt", #Ishmael; Or, In the Depths by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/29866/pg29866.txt", #Hidden hand by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/76591/pg76591.txt", #The deserted wife by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/29729/pg29729.txt", #Victor's Triumph by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/16094/pg16094.txt", #For Woman's Love by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/69828/pg69828.txt", #The bride's fate by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/3792/pg3792.txt",   #Capitola the madcap by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/16039/pg16039.txt", #The Lost Lady of Lone by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/75497/pg75497.txt", #The Lady of the Isle : or, the Island Princess by Southworth
    "https://www.gutenberg.org/cache/epub/69714/pg69714.txt", #The discarded daughter; or, The children of the isle by Southworth
    "https://www.gutenberg.org/cache/epub/70811/pg70811.txt", #Gloria : A novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/36713/pg36713.txt", #The Haunted Homestead: A Novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/69809/pg69809.txt", #For whose sake? by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/68610/pg68610.txt", #Love's labor won by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/70131/pg70131.txt", #How he won her by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/24337/pg24337.txt", #Capitola's peril by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/71098/pg71098.txt", #Dorothy Harcourt's secret : Sequel to "A deed without a name" by Southworth
    "https://www.gutenberg.org/cache/epub/70476/pg70476.txt", #India : the pearl of Pearl River by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/70855/pg70855.txt", #Lilith : A novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/70776/pg70776.txt", #The curse of Clifton : or, the widowed bride by Southworth
    "https://www.gutenberg.org/cache/epub/68273/pg68273.txt", #Love's bitterest cup by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/32757/pg32757.txt", #Tried for Her Life by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/14382/pg14382.txt", #The Missing Bride by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/69675/pg69675.txt", #Allworth Abbey by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/75006/pg75006.txt", #Fair play : a novel by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/69972/pg69972.txt", #The changed brides by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/6376/pg6376.txt",   #Self-Raised; Or, From the Depths by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/75317/pg75317.txt", #When shadows die by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/76916/pg76916.txt", #Em's husband : A sequel to "Em" by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/77295/pg77295.txt", #Brandon Coyle's wife : a sequel to "A skeleton in the closet" by Southworth
    "https://www.gutenberg.org/cache/epub/79290/pg79290.txt", #The fatal marriage : or, Orville Deville by Emma Dorothy Eliza Nevitte Southworth
    "https://www.gutenberg.org/cache/epub/22047/pg22047.txt", #The Love Affairs of an Old Maid by Lilian Bell
    "https://www.gutenberg.org/cache/epub/41646/pg41646.txt", #Emmeline, the Orphan of the Castle by Charlotte Smith
    "https://www.gutenberg.org/cache/epub/2601/pg2601.txt",   #Heartsease; Or, The Brother's Wife by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5700/pg5700.txt",   #Love and Life: An Old Story in Eighteenth Century Costume by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/6006/pg6006.txt",   #Under the Storm by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3610/pg3610.txt",   #The Daisy Chain, or Aspirations by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/2505/pg2505.txt",   #The Heir of Redclyffe by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3292/pg3292.txt",   #The Clever Woman of the Family by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3048/pg3048.txt",   #The Little Duke: Richard the Fearless by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5080/pg5080.txt",   #Magnum Bonum; Or, Mother Carey's Brood by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/26156/pg26156.txt", #Hopes and Fears by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/203/pg203.txt",     #Uncle Tom's Cabin by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/12354/pg12354.txt", #Pink and White Tyranny by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/55012/pg55012.txt", #Dred: A Tale of the Great Dismal Swamp by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/47874/pg47874.txt", #My Wife and I; Or, Harry Henderson's History by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/31522/pg31522.txt", #The Pearl of Orr's Island: A Story of the Coast of Maine by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/47958/pg47958.txt", #The Minister's Wooing by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/43076/pg43076.txt", #Agnes of Sorrento by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/48603/pg48603.txt", #We and Our Neighbors; or, The Records of an Unfashionable Street by Stowe
    "https://www.gutenberg.org/cache/epub/45415/pg45415.txt", #The Chimney-Corner by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/67383/pg67383.txt", #Little Foxes by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/48190/pg48190.txt", #Poganuc People: Their Loves and Lives by Harriet Beecher Stowe
    "https://www.gutenberg.org/cache/epub/5843/pg5843.txt",   #The Young Step-Mother; Or, A Chronicle of Mistakes by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/6331/pg6331.txt",   #The Pillars of the House; Or, Under Wode, Under Rode, Vol. 1 (of 2) by Yonge
    "https://www.gutenberg.org/cache/epub/5124/pg5124.txt",   #Henrietta's Wish; Or, Domineering by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/44721/pg44721.txt", #The Pillars of the House; Or, Under Wode, Under Rode, Vol. 2 (of 2) by Yonge
    "https://www.gutenberg.org/cache/epub/5274/pg5274.txt",   #The Chaplet of Pearls by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4235/pg4235.txt",   #Dynevor Terrace; Or, The Clue of Life — Volume 1 by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3744/pg3744.txt",   #The Trial; Or, More Links of the Daisy Chain by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5708/pg5708.txt",   #Stray Pearls: Memoirs of Margaret De Ribaumont, Viscountess of Bellaise by Yonge
    "https://www.gutenberg.org/cache/epub/32200/pg32200.txt", #Sowing and Sewing: A Sexagesima Story by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5251/pg5251.txt",   #The Long Vacation by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/6007/pg6007.txt",   #The Two Sides of the Shield by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/12449/pg12449.txt", #A Reputed Changeling; Or, Three Seventh Years Two Centuries Ago by Yonge
    "https://www.gutenberg.org/cache/epub/4236/pg4236.txt",   #Dynevor Terrace; Or, The Clue of Life — Volume 2 by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/9959/pg9959.txt",   #The Armourer's Prentices by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4364/pg4364.txt",   #The Lances of Lynwood by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3139/pg3139.txt",   #The Dove in the Eagle's Nest by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4267/pg4267.txt",   #Abbeychurch; Or, Self-Control and Self-Conceit by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/2573/pg2573.txt",   #The Caged Lion by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5156/pg5156.txt",   #Beechcroft at Rockstone by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4271/pg4271.txt",   #A Modern Telemachus by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/5313/pg5313.txt",   #The Herd Boy and His Hermit by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4296/pg4296.txt",   #Friarswood Post Office by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/21223/pg21223.txt", #The Carbonels by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/7387/pg7387.txt",   #Grisly Grisell; Or, The Laidly Lady of Whitburn: A Tale of the Wars of the…
    "https://www.gutenberg.org/cache/epub/20323/pg20323.txt", #That Stick by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4659/pg4659.txt",   #Lady Hester; Or, Ursula's Narrative by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/9926/pg9926.txt",   #The Two Guardians by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4053/pg4053.txt",   #Nuttie's Father by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4944/pg4944.txt",   #Scenes and Characters, or, Eighteen Months at Beechcroft by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/12485/pg12485.txt", #The Three Brides by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/3696/pg3696.txt",   #The Prince and the Page: A Story of the Last Crusade by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/4347/pg4347.txt",   #My Young Alcides: A Faded Photograph by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/24651/pg24651.txt", #Old Times at Otterbourne by Charlotte M. Yonge
    "https://www.gutenberg.org/cache/epub/25493/pg25493.txt", #A Cathedral Courtship by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/721/pg721.txt",     #The Birds' Christmas Carol by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/18531/pg18531.txt", #Timothy's Quest by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/15630/pg15630.txt", #Polly Oliver's Problem by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/13506/pg13506.txt", #The Story of Patsy by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/28877/pg28877.txt", #Penelope's Progress by Kate Douglas Smith Wiggin
    "https://www.gutenberg.org/cache/epub/28006/pg28006.txt", #The Perpetual Curate by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/10052/pg10052.txt", #The Open Door, and the Portrait. by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/41286/pg41286.txt", #Miss Marjoribanks by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/28629/pg28629.txt", #Phoebe, Junior by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/48197/pg48197.txt", #Hester: A Story of Contemporary Life, Volume 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/48199/pg48199.txt", #Hester: A Story of Contemporary Life, Volume 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55868/pg55868.txt", #Lady William by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/54106/pg54106.txt", #Neighbours on the Green by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59918/pg59918.txt", #The Story of a Governess by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/42045/pg42045.txt", #The Curate in Charge by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/11521/pg11521.txt", #A Beleaguered City by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/42013/pg42013.txt", #Salem Chapel, v. 1/2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/54108/pg54108.txt", #Squire Arden; volume 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47619/pg47619.txt", #At His Gates: A Novel. Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/45816/pg45816.txt", #The House on the Moor, v. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63902/pg63902.txt", #The Duke's Daughter; and, The Fugitives; vol. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/28637/pg28637.txt", #The Marriage of Elinor by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55122/pg55122.txt", #The Athelings; or, the Three Gifts. Complete by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/51265/pg51265.txt", #The Last of the Mortimers: A Story in Two Voices by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/53744/pg53744.txt", #Sir Robert's Fortune: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/71919/pg71919.txt", #Christian Melville by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/53583/pg53583.txt", #Ombra by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55827/pg55827.txt", #Who Was Lost and Is Found: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/45818/pg45818.txt", #The House on the Moor, v. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/44080/pg44080.txt", #Madonna Mary by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47555/pg47555.txt", #The Wizard's Son, Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/54122/pg54122.txt", #Squire Arden; volume 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55155/pg55155.txt", #Old Mr. Tredgold by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/52575/pg52575.txt", #The Cuckoo in the Nest, v. 1/2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47591/pg47591.txt", #The Ladies Lindores, Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/48198/pg48198.txt", #Hester: A Story of Contemporary Life, Volume 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/52060/pg52060.txt", #The Sorceress (complete) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63562/pg63562.txt", #Harry Joscelyn; vol. 3 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65329/pg65329.txt", #Mrs. Arthur; vol. 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65153/pg65153.txt", #Within the Precincts by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65328/pg65328.txt", #Mrs. Arthur; vol. 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/72221/pg72221.txt", #Carità by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58462/pg58462.txt", #The Story of Valentine and His Brother by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/49597/pg49597.txt", #It was a Lover and His Lass by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47620/pg47620.txt", #At His Gates: A Novel. Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47557/pg47557.txt", #The Wizard's Son, Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/64540/pg64540.txt", #The Greatest Heiress in England by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/61916/pg61916.txt", #Effie Ogilvie: the story of a young life (Complete) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/52388/pg52388.txt", #Whiteladies by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/10050/pg10050.txt", #A Little Pilgrim: Stories of the Seen and the Unseen by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65226/pg65226.txt", #John, A Love Story; vol. 1 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/29890/pg29890.txt", #The Doctor's Family by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/61954/pg61954.txt", #The Lady's Walk by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63142/pg63142.txt", #Harry Joscelyn; vol. 1 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/64778/pg64778.txt", #He that will not when he may; vol. II by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59055/pg59055.txt", #The Heir Presumptive and the Heir Apparent by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/54841/pg54841.txt", #Brownlows: A Novel by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59759/pg59759.txt", #The Executor by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/71671/pg71671.txt", #Innocent : a tale of modern life by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65631/pg65631.txt", #May; vol. I by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65458/pg65458.txt", #The Primrose Path: A Chapter in the Annals of the Kingdom of Fife by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/62466/pg62466.txt", #The Prodigals and Their Inheritance; Complete by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/52756/pg52756.txt", #The Cuckoo in the Nest, v. 2/2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/61445/pg61445.txt", #A House Divided Against Itself (Complete) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58710/pg58710.txt", #The Land of Darkness by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/53645/pg53645.txt", #Heart and Cross by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/66376/pg66376.txt", #Young Musgrave by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63903/pg63903.txt", #The Duke's Daughter; and, The Fugitives; vol. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/30692/pg30692.txt", #Sir Tom by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47618/pg47618.txt", #At His Gates: A Novel. Vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/74734/pg74734.txt", #Caleb Field : A tale of the Puritans by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/61782/pg61782.txt", #A Poor Gentleman by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47592/pg47592.txt", #The Ladies Lindores, Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55784/pg55784.txt", #Two Strangers by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47593/pg47593.txt", #The Ladies Lindores, Vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63158/pg63158.txt", #Harry Joscelyn; vol. 2 of 3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58707/pg58707.txt", #Kirsteen: The Story of a Scotch Family Seventy Years Ago by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/45817/pg45817.txt", #The House on the Moor, v. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58253/pg58253.txt", #The Minister's Wife by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/64779/pg64779.txt", #He that will not when he may; vol. III by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59720/pg59720.txt", #The Son of His Father; vol. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55166/pg55166.txt", #The Unjust Steward; or, The Minister's Debt by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/52615/pg52615.txt", #The Two Marys by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65633/pg65633.txt", #May; vol. II by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/55140/pg55140.txt", #A House in Bloomsbury by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63302/pg63302.txt", #Cousin Mary by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59721/pg59721.txt", #The Son of His Father; vol. 2/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59424/pg59424.txt", #The Railway Man and His Children by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/47556/pg47556.txt", #The Wizard's Son, Vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/61482/pg61482.txt", #The Mystery of Mrs. Blencarrow by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65227/pg65227.txt", #John, A Love Story; vol. 2 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58323/pg58323.txt", #The Three Brothers; Complete by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/74930/pg74930.txt", #Memoirs and resolutions of Adam Graeme of Mossgray, including some chronicles…
    "https://www.gutenberg.org/cache/epub/57988/pg57988.txt", #A son of the soil by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63901/pg63901.txt", #The Duke's Daughter; and, The Fugitives; vol. 1/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/64777/pg64777.txt", #He that will not when he may; vol. I by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/10051/pg10051.txt", #The Little Pilgrim: Further Experiences. by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65935/pg65935.txt", #For love and life; vol. 2 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/15410/pg15410.txt", #A Little Pilgrim in the Unseen by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/60018/pg60018.txt", #The Son of His Father; vol. 3/3 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/63582/pg63582.txt", #Oliver's Bride; A true Story by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/59326/pg59326.txt", #The Quiet Heart by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/65934/pg65934.txt", #For love and life; vol. 1 of 2 by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/73086/pg73086.txt", #Harry Muir : A story of Scottish life, vol. 3 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/72777/pg72777.txt", #Harry Muir : A story of Scottish life, vol. 2 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/72715/pg72715.txt", #Harry Muir : A story of Scottish life, vol. 1 (of 3) by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/78381/pg78381.txt", #An odd couple by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58459/pg58459.txt", #Lady Car: The Sequel of a Life by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/58446/pg58446.txt", #Sons and Daughters by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/29891/pg29891.txt", #The Rector by Mrs. Oliphant
    "https://www.gutenberg.org/cache/epub/24898/pg24898.txt", #Robert Elsmere by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/8076/pg8076.txt",   #The History of David Grieve by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/13728/pg13728.txt", #Marcella by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/9633/pg9633.txt",   #Sir George Tressady — Volume I by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/9634/pg9634.txt",   #Sir George Tressady — Volume II by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/9441/pg9441.txt",   #Helbeck of Bannisdale — Volume I by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/9442/pg9442.txt",   #Helbeck of Bannisdale — Volume II by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/13432/pg13432.txt", #Miss Bretherton by Mrs. Humphry Ward
    "https://www.gutenberg.org/cache/epub/287/pg287.txt",     #Remember the Alamo by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/16258/pg16258.txt", #The Squire of Sandal-Side: A Pastoral Romance by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/29909/pg29909.txt", #A Singer from the Sea by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/32144/pg32144.txt", #Jan Vedder's Wife by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/31835/pg31835.txt", #Prisoners of Conscience by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/17173/pg17173.txt", #The Bow of Orange Ribbon: A Romance of New York by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/7062/pg7062.txt",   #A Daughter of Fife by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/9374/pg9374.txt",   #A Knight of the Nets by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/6806/pg6806.txt",   #The Hallam Succession by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/33195/pg33195.txt", #Was It Right to Forgive? A Domestic Romance by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/34628/pg34628.txt", #I, Thou, and the Other One: A Love Story by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/33599/pg33599.txt", #A Rose of a Hundred Leaves: A Love Story by Amelia E. Barr
    "https://www.gutenberg.org/cache/epub/46363/pg46363.txt", #Her Dark Inheritance by Mrs. E. Burke Collins
    "https://www.gutenberg.org/cache/epub/70139/pg70139.txt", #A bitter reckoning; or, Violet Arleigh by Mrs. E. Burke Collins
    "https://www.gutenberg.org/cache/epub/53009/pg53009.txt", #Patience Sparhawk and Her Times: A Novel by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/3706/pg3706.txt",   #The Valiant Runaways by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/50169/pg50169.txt", #Hermia Suydam by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/35512/pg35512.txt", #A Daughter of the Vine by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/12833/pg12833.txt", #What Dreams May Come by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/67075/pg67075.txt", #A Whirl Asunder by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/68222/pg68222.txt", #His fortunate Grace by Gertrude Franklin Horn Atherton
    "https://www.gutenberg.org/cache/epub/51103/pg51103.txt", #A Chautauqua Idyl by Grace Livingston Hill
    "https://www.gutenberg.org/cache/epub/26742/pg26742.txt", #The Chautauqua Girls At Home by Pansy
    "https://www.gutenberg.org/cache/epub/20808/pg20808.txt", #Three People by Pansy
    "https://www.gutenberg.org/cache/epub/9091/pg9091.txt",   #Ester Ried Yet Speaking by Pansy
    "https://www.gutenberg.org/cache/epub/45537/pg45537.txt", #Interrupted by Pansy
    "https://www.gutenberg.org/cache/epub/54078/pg54078.txt", #Ruth Erskine's Crosses by Pansy
    "https://www.gutenberg.org/cache/epub/9648/pg9648.txt",   #Tip Lewis and His Lamp by Pansy
    "https://www.gutenberg.org/cache/epub/12662/pg12662.txt", #Four Girls at Chautauqua by Pansy
    "https://www.gutenberg.org/cache/epub/60174/pg60174.txt", #The Children of the Abbey: A Tale by Regina Maria Roche
    "https://www.gutenberg.org/cache/epub/17886/pg17886.txt", #Jerome, A Poor Man: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/17428/pg17428.txt", #Pembroke: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/17792/pg17792.txt", #The Jamesons by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/17885/pg17885.txt", #Madelon: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/17891/pg17891.txt", #Evelina's Garden by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/17790/pg17790.txt", #Jane Field: A Novel by Mary Eleanor Wilkins Freeman
    "https://www.gutenberg.org/cache/epub/41655/pg41655.txt", #Stephen: A Soldier of the Cross by Florence Morse Kingsley
    "https://www.gutenberg.org/cache/epub/29581/pg29581.txt", #The Bondwoman by Marah Ellis Ryan
    "https://www.gutenberg.org/cache/epub/36246/pg36246.txt", #Told in the Hills: A Novel by Marah Ellis Ryan
    "https://www.gutenberg.org/cache/epub/2374/pg2374.txt",   #Dora Thorne by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/33989/pg33989.txt", #Love Works Wonders: A Novel by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/31489/pg31489.txt", #A Mad Love by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/41932/pg41932.txt", #A Fair Mystery: The Story of a Coquette by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/12886/pg12886.txt", #The Coquette's Victim by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/13162/pg13162.txt", #Coralie by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/15181/pg15181.txt", #My Mother's Rival by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/15183/pg15183.txt", #The Tragedy of the Chain Pier by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/15182/pg15182.txt", #Marion Arleigh's Penance by Charlotte M. Brame
    "https://www.gutenberg.org/cache/epub/12669/pg12669.txt", #Marriage by Susan Ferrier
    "https://www.gutenberg.org/cache/epub/46708/pg46708.txt", #The Dead Letter: An American Romance by Metta Victoria Fuller Victor
    "https://www.gutenberg.org/cache/epub/46586/pg46586.txt", #Alice Wilde: The Raftsman's Daughter. A Forest Romance by Victor
    "https://www.gutenberg.org/cache/epub/20754/pg20754.txt", #The Blunders of a Bashful Man by Metta Victoria Fuller Victor
    "https://www.gutenberg.org/cache/epub/68363/pg68363.txt", #Nat Wolfe; or, The gold hunters: A romance of Pike's Peak and New York by Victor
    "https://www.gutenberg.org/cache/epub/1327/pg1327.txt",   #Elizabeth and Her German Garden by Elizabeth Von Arnim
    "https://www.gutenberg.org/cache/epub/5991/pg5991.txt",   #The Solitary Summer by Elizabeth Von Arnim
    "https://www.gutenberg.org/cache/epub/31879/pg31879.txt", #Coelebs In Search of a Wife by Hannah More
    "https://www.gutenberg.org/cache/epub/23106/pg23106.txt", #Helen and Arthur; or, Miss Thusa's Spinning Wheel by Caroline Lee Hentz
    "https://www.gutenberg.org/cache/epub/20462/pg20462.txt", #Ernest Linwood; or, The Inner Life of the Author by Caroline Lee Hentz
    "https://www.gutenberg.org/cache/epub/21690/pg21690.txt", #Flint: His Faults, His Friendships and His Fortunes by Maud Wilder Goodwin
    "https://www.gutenberg.org/cache/epub/54066/pg54066.txt", #The Younger Sister: A Novel, Volumes 1-3 by Mrs. Hubback
    "https://www.gutenberg.org/cache/epub/70732/pg70732.txt", #The old vicarage : A novel by Mrs. Hubback
    "https://www.gutenberg.org/cache/epub/23780/pg23780.txt", #A Little Girl in Old New York by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/23781/pg23781.txt", #A Little Girl of Long Ago; Or, Hannah Ann by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/28648/pg28648.txt", #A Little Girl in Old Philadelphia by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/23786/pg23786.txt", #A Little Girl in Old Boston by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/30436/pg30436.txt", #Hope Mills; Or, Between Friend and Sweetheart by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/43659/pg43659.txt", #The Old Woman Who Lived in a Shoe; Or, There's No Place Like Home by Douglas
    "https://www.gutenberg.org/cache/epub/24376/pg24376.txt", #Floyd Grandon's Honor by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/36907/pg36907.txt", #In Wild Rose Time by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/40525/pg40525.txt", #Kathie's Soldiers by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/71729/pg71729.txt", #Seven daughters by Amanda M. Douglas
    "https://www.gutenberg.org/cache/epub/25551/pg25551.txt", #Six Girls: A Home Story by Fannie Belle Irving
    "https://www.gutenberg.org/cache/epub/134/pg134.txt",     #Maria; Or, The Wrongs of Woman by Mary Wollstonecraft
    "https://www.gutenberg.org/cache/epub/16357/pg16357.txt", #Mary: A Fiction by Mary Wollstonecraft
    "https://www.gutenberg.org/cache/epub/37355/pg37355.txt", #Pray You, Sir, Whose Daughter? by Helen H. Gardener
    "https://www.gutenberg.org/cache/epub/42328/pg42328.txt", #An Unofficial Patriot by Helen H. Gardener
    "https://www.gutenberg.org/cache/epub/25481/pg25481.txt", #Little Grandfather by Sophie May
    "https://www.gutenberg.org/cache/epub/23540/pg23540.txt", #The Twin Cousins by Sophie May
    "https://www.gutenberg.org/cache/epub/25507/pg25507.txt", #Little Grandmother by Sophie May
    "https://www.gutenberg.org/cache/epub/25356/pg25356.txt", #Aunt Madge's Story by Sophie May
    "https://www.gutenberg.org/cache/epub/25484/pg25484.txt", #Captain Horace by Sophie May
    "https://www.gutenberg.org/cache/epub/20984/pg20984.txt", #Prudy Keeping House by Sophie May
    "https://www.gutenberg.org/cache/epub/24711/pg24711.txt", #Little Prudy by Sophie May
    "https://www.gutenberg.org/cache/epub/48648/pg48648.txt", #Doctor Papa by Sophie May
    "https://www.gutenberg.org/cache/epub/20699/pg20699.txt", #Dotty Dimple at Her Grandmother's by Sophie May
    "https://www.gutenberg.org/cache/epub/11257/pg11257.txt", #Little Folks Astray by Sophie May
    "https://www.gutenberg.org/cache/epub/19247/pg19247.txt", #Dotty Dimple's Flyaway by Sophie May
    "https://www.gutenberg.org/cache/epub/48951/pg48951.txt", #Dotty Dimple at School by Sophie May
    "https://www.gutenberg.org/cache/epub/25396/pg25396.txt", #Dotty Dimple At Home by Sophie May
    "https://www.gutenberg.org/cache/epub/49227/pg49227.txt", #Kittyleen by Sophie May
    "https://www.gutenberg.org/cache/epub/14202/pg14202.txt", #Little Prudy's Sister Susy by Sophie May
    "https://www.gutenberg.org/cache/epub/49519/pg49519.txt", #Jimmy Boy by Sophie May
    "https://www.gutenberg.org/cache/epub/16390/pg16390.txt", #Little Prudy's Dotty Dimple by Sophie May
    "https://www.gutenberg.org/cache/epub/48862/pg48862.txt", #Little Pitchers by Sophie May
    "https://www.gutenberg.org/cache/epub/49186/pg49186.txt", #Flaxie Growing Up by Sophie May
    "https://www.gutenberg.org/cache/epub/16383/pg16383.txt", #Dotty Dimple Out West by Sophie May
    "https://www.gutenberg.org/cache/epub/49686/pg49686.txt", #Little Prudy's Cousin Grace by Sophie May
    "https://www.gutenberg.org/cache/epub/10320/pg10320.txt", #Dotty Dimple at Play by Sophie May
    "https://www.gutenberg.org/cache/epub/367/pg367.txt",     #The Country of the Pointed Firs by Sarah Orne Jewett
    "https://www.gutenberg.org/cache/epub/27923/pg27923.txt", #Betty Leicester: A Story For Girls by Sarah Orne Jewett
    "https://www.gutenberg.org/cache/epub/41831/pg41831.txt", #Betty Leicester's Christmas by Sarah Orne Jewett
    "https://www.gutenberg.org/cache/epub/23795/pg23795.txt", #Katie Robertson : A girls story of factory life by Margaret E. Winslow
    "https://www.gutenberg.org/cache/epub/335/pg335.txt",     #Frances Waldeaux: A Novel by Rebecca Harding Davis
    "https://www.gutenberg.org/cache/epub/515/pg515.txt",     #Margret Howth: A Story of To-day by Rebecca Harding Davis
    "https://www.gutenberg.org/cache/epub/27811/pg27811.txt", #Macaria by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/4209/pg4209.txt",   #At the Mercy of Tiberius by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/31620/pg31620.txt", #Vashti; Or, Until Death Us Do Part by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/4553/pg4553.txt",   #St. Elmo by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/4246/pg4246.txt",   #Beulah by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/15470/pg15470.txt", #Inez: A Tale of the Alamo by Augusta J. Evans
    "https://www.gutenberg.org/cache/epub/2807/pg2807.txt",   #To Have and to Hold by Mary Johnston
    "https://www.gutenberg.org/cache/epub/21886/pg21886.txt", #Prisoners of Hope: A Tale of Colonial Virginia by Mary Johnston
    "https://www.gutenberg.org/cache/epub/25118/pg25118.txt", #When Grandmamma Was New: The Story of a Virginia Childhood by Marion Harland
    "https://www.gutenberg.org/cache/epub/46505/pg46505.txt", #Alone by Marion Harland
    "https://www.gutenberg.org/cache/epub/5622/pg5622.txt",   #At Last: A Novel by Marion Harland
    "https://www.gutenberg.org/cache/epub/36414/pg36414.txt", #Jessamine: A Novel by Marion Harland
    "https://www.gutenberg.org/cache/epub/48461/pg48461.txt", #Husks by Marion Harland
    "https://www.gutenberg.org/cache/epub/50512/pg50512.txt", #Mr. Wayt's Wife's Sister by Marion Harland
    "https://www.gutenberg.org/cache/epub/64117/pg64117.txt", #The Christmas Holly by Marion Harland
    "https://www.gutenberg.org/cache/epub/69636/pg69636.txt", #Salome Shepard, reformer by Helen M. Winslow
    "https://www.gutenberg.org/cache/epub/65290/pg65290.txt", #Among the Lindens by Evelyn Raymond
    "https://www.gutenberg.org/cache/epub/67567/pg67567.txt", #The Little Lady of the Horse by Evelyn Raymond
    "https://www.gutenberg.org/cache/epub/65223/pg65223.txt", #Mixed Pickles by Evelyn Raymond
    "https://www.gutenberg.org/cache/epub/15546/pg15546.txt", #The Last of the Peterkins by Lucretia P. Hale 
    "https://www.gutenberg.org/cache/epub/22052/pg22052.txt", #Standish of Standish: A Story of the Pilgrims by Jane G. Austin
    "https://www.gutenberg.org/cache/epub/67608/pg67608.txt", #Betty Alden: The first-born daughter of the Pilgrims by Jane G. Austin
    "https://www.gutenberg.org/cache/epub/4676/pg4676.txt",   #Outpost by Jane G. Austin
    "https://www.gutenberg.org/cache/epub/24828/pg24828.txt", #Margaret Montfort by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/24826/pg24826.txt", #Hildegarde's Holiday: A Story for Girls by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/22293/pg22293.txt", #Three Margarets by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/25448/pg25448.txt", #Peggy by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/27607/pg27607.txt", #Rosin the Beau by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/16473/pg16473.txt", #Queen Hildegarde by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/41603/pg41603.txt", #Toto's Merry Winter by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/35281/pg35281.txt", #The Joyous Story of Toto by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/7824/pg7824.txt",   #Melody : The Story of a Child by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/34218/pg34218.txt", #Hildegarde's Home by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/27251/pg27251.txt", #"Some Say"; Neighbours in Cyrus by Laura Elizabeth Howe Richards
    "https://www.gutenberg.org/cache/epub/23859/pg23859.txt", #A Venetian June by Anna Fuller
    "https://www.gutenberg.org/cache/epub/27949/pg27949.txt", #Daisy by Susan Warner
    "https://www.gutenberg.org/cache/epub/8874/pg8874.txt",   #Queechy by Susan Warner
    "https://www.gutenberg.org/cache/epub/36159/pg36159.txt", #The Letter of Credit by Susan Warner
    "https://www.gutenberg.org/cache/epub/27618/pg27618.txt", #The End of a Coil by Susan Warner
    "https://www.gutenberg.org/cache/epub/26828/pg26828.txt", #A Red Wallflower by Susan Warner
    "https://www.gutenberg.org/cache/epub/30148/pg30148.txt", #The House in Town by Susan Warner
    "https://www.gutenberg.org/cache/epub/29824/pg29824.txt", #Diana by Susan Warner
    "https://www.gutenberg.org/cache/epub/18689/pg18689.txt", #The Wide, Wide World by Susan Warner
    "https://www.gutenberg.org/cache/epub/12963/pg12963.txt", #Melbourne House, Volume 1 by Susan Warner
    "https://www.gutenberg.org/cache/epub/30146/pg30146.txt", #What She Could by Susan Warner
    "https://www.gutenberg.org/cache/epub/28524/pg28524.txt", #Nobody by Susan Warner
    "https://www.gutenberg.org/cache/epub/30149/pg30149.txt", #Trading by Susan Warner
    "https://www.gutenberg.org/cache/epub/16918/pg16918.txt", #Hills of the Shatemuc by Susan Warner
    "https://www.gutenberg.org/cache/epub/8954/pg8954.txt",   #Lady Audley's Secret by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75840/pg75840.txt", #The trail of the serpent by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/11720/pg11720.txt", #Fenton's Quest by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9189/pg9189.txt",   #Henry Dunbar: A Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/35485/pg35485.txt", #The Doctor's Wife: A Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9475/pg9475.txt",   #The Lovels of Arden by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/50037/pg50037.txt", #Wyllard's Weird: A Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/70938/pg70938.txt", #The day will come : a novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/48020/pg48020.txt", #Aurora Floyd, Vol. 1 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/48021/pg48021.txt", #Aurora Floyd, Vol. 2 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/48022/pg48022.txt", #Aurora Floyd, Vol. 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/57405/pg57405.txt", #All along the River: A Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/10905/pg10905.txt", #Phantom Fortune, a Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/74385/pg74385.txt", #The Venetians : A novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9052/pg9052.txt",   #The Golden Calf by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9377/pg9377.txt",   #London Pride, Or, When the World Was Younger by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/34542/pg34542.txt", #John Marchmont's Legacy, Volumes 1-3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/73931/pg73931.txt", #The cloven foot : A novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/74484/pg74484.txt", #The Octoroon by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9362/pg9362.txt",   #Birds of Prey by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/76927/pg76927.txt", #Only a clod by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9102/pg9102.txt",   #Run to Earth: A Novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/26236/pg26236.txt", #Vixen, Volume I. by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/26237/pg26237.txt", #Vixen, Volume II. by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/26238/pg26238.txt", #Vixen, Volume III. by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75125/pg75125.txt", #Eleanor's victory by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/71631/pg71631.txt", #His darling sin by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/76502/pg76502.txt", #The lady's mile : a novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/9259/pg9259.txt",   #Charlotte's Inheritance by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75410/pg75410.txt", #The fatal three, vol. I by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75411/pg75411.txt", #The fatal three, vol. II by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75412/pg75412.txt", #The fatal three, vol. III by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75506/pg75506.txt", #Asphodel : a novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75875/pg75875.txt", #Lucius Davoren; or, Publicans and sinners, vol. 1 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75876/pg75876.txt", #Lucius Davoren; or, Publicans and sinners, vol. 2 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/75877/pg75877.txt", #Lucius Davoren; or, Publicans and sinners, vol. 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/77631/pg77631.txt", #Rupert Godwin : A novel by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/41339/pg41339.txt", #Mount Royal: A Novel. Volume 1 of 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/67237/pg67237.txt", #An open verdict : a novel, volume 1 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/72236/pg72236.txt", #An open verdict : a novel, volume 2 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/68040/pg68040.txt", #An open verdict : a novel, volume 3 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/57086/pg57086.txt", #A Strange World: A Novel. Volume 1 (of 3) by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/41374/pg41374.txt", #Mohawks: A Novel. Volume 1 of 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/41375/pg41375.txt", #Mohawks: A Novel. Volume 2 of 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/41376/pg41376.txt", #Mohawks: A Novel. Volume 3 of 3 by M. E. Braddon
    "https://www.gutenberg.org/cache/epub/23641/pg23641.txt", #The Forsaken Inn: A Novel by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/4047/pg4047.txt",   #The Leavenworth Case by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/21617/pg21617.txt", #That Affair Next Door by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/1167/pg1167.txt",   #A Strange Disappearance by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/33301/pg33301.txt", #The Sword of Damocles: A Story of New York Life by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/31681/pg31681.txt", #Hand and Ring by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/5162/pg5162.txt",   #Agatha Webb by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/33305/pg33305.txt", #Lost Man's Lane: A Second Episode in the Life of Amelia Butterworth by Green
    "https://www.gutenberg.org/cache/epub/32439/pg32439.txt", #The Doctor, his Wife, and the Clock by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/33695/pg33695.txt", #X Y Z: A Detective Story by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/36758/pg36758.txt", #Cynthia Wakeham's Money by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/22809/pg22809.txt", #The Hermit Of ——— Street by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/56787/pg56787.txt", #7 to 12: A Detective Story by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/57643/pg57643.txt", #Doctor Izard by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/6805/pg6805.txt",   #The Mill Mystery by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/22806/pg22806.txt", #The Bronze Hand by Anna Katharine Green
    "https://www.gutenberg.org/cache/epub/24750/pg24750.txt", #Mizora: A Prophecy by Mary E. Bradley Lane
    "https://www.gutenberg.org/cache/epub/770/pg770.txt",     #The Story of the Treasure Seekers by E. Nesbit
    "https://www.gutenberg.org/cache/epub/40814/pg40814.txt", #Ruth Hall: A Domestic Tale of the Present Time by Fanny Fern
    "https://www.gutenberg.org/cache/epub/41542/pg41542.txt", #Rose Clark by Fanny Fern
    "https://www.gutenberg.org/cache/epub/1905/pg1905.txt",   #The Governess; Or, The Little Female Academy by Sarah Fielding
    "https://www.gutenberg.org/cache/epub/79731/pg79731.txt", #On the edge of a moor by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/22243/pg22243.txt", #Dwell Deep; or, Hilda Thorn's Life Story by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/11470/pg11470.txt", #His big opportunity by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/22232/pg22232.txt", #The Carved Cupboard by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/10777/pg10777.txt", #Probable Sons by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/76174/pg76174.txt", #Legend-led by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/72454/pg72454.txt", #What the wind did by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/10880/pg10880.txt", #Teddy's Button by Amy Le Feuvre
    "https://www.gutenberg.org/cache/epub/35538/pg35538.txt", #The Squatter and the Don by María Amparo Ruiz de Burton
    "https://www.gutenberg.org/cache/epub/79593/pg79593.txt", #Work, wait, win by Ruth Lamb
    "https://www.gutenberg.org/cache/epub/73416/pg73416.txt", #Of no account by Ruth Lamb
    "https://www.gutenberg.org/cache/epub/77531/pg77531.txt", #Midsummer at Hay-Lodge by Ruth Lamb
    "https://www.gutenberg.org/cache/epub/78365/pg78365.txt", #Only a girl-wife by Ruth Lamb
    "https://www.gutenberg.org/cache/epub/78930/pg78930.txt", #Taught by experience by Ruth Lamb
    "https://www.gutenberg.org/cache/epub/54060/pg54060.txt", #Beyond the Gates by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/18646/pg18646.txt", #Gypsy's Cousin Joy by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/48443/pg48443.txt", #A Singular Life by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/18582/pg18582.txt", #Gypsy Breynton by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/30540/pg30540.txt", #The Gates Between by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/54230/pg54230.txt", #The Gates Ajar by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/34256/pg34256.txt", #The Supply at Saint Agatha's by Elizabeth Stuart Phelps
    "https://www.gutenberg.org/cache/epub/2770/pg2770.txt",   #Five Little Peppers and How They Grew by Margaret Sidney
    "https://www.gutenberg.org/cache/epub/5632/pg5632.txt",   #Five Little Peppers Midway by Margaret Sidney
    "https://www.gutenberg.org/cache/epub/71146/pg71146.txt", #Phronsie Pepper : The youngest of the "Five Little Peppers" by Margaret Sidney
    "https://www.gutenberg.org/cache/epub/7498/pg7498.txt",   #Five Little Peppers Grown Up by Margaret Sidney
    "https://www.gutenberg.org/cache/epub/69461/pg69461.txt", #Rondah; or, thirty-three years in a star by Florence Carpenter Dieudonné
    "https://www.gutenberg.org/cache/epub/10433/pg10433.txt", #A Flock of Girls and Boys by Nora Perry
    "https://www.gutenberg.org/cache/epub/41256/pg41256.txt", #Memoirs of Emma Courtney by Mary Hays
    "https://www.gutenberg.org/cache/epub/36433/pg36433.txt", #Chronicles of the Schonberg-Cotta Family by Elizabeth Rundle Charles
    "https://www.gutenberg.org/cache/epub/75740/pg75740.txt", #The Draytons and the Davenants : A story of the Civil Wars by Charles
    "https://www.gutenberg.org/cache/epub/61247/pg61247.txt", #Attila and His Conquerors: A Story of the Days of St. Patrick and St. Leo the…
    "https://www.gutenberg.org/cache/epub/75741/pg75741.txt", #On both sides of the sea : A story of the Commonwealth and the Restoration
    "https://www.gutenberg.org/cache/epub/9387/pg9387.txt",   #Theresa Marchmont, or, the Maid of Honour: A Tale by Mrs. Gore
    "https://www.gutenberg.org/cache/epub/12352/pg12352.txt", #Iola Leroy; Or, Shadows Uplifted by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/cache/epub/11053/pg11053.txt", #Minnie's sacrifice by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/cache/epub/11022/pg11022.txt", #Sowing and reaping : a temperance story by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/cache/epub/11056/pg11056.txt", #Trial and triumph by Frances Ellen Watkins Harper
    "https://www.gutenberg.org/cache/epub/30366/pg30366.txt", #Zoe by Evelyn Whitaker
    "https://www.gutenberg.org/cache/epub/73760/pg73760.txt", #Laddie, and Miss Toosey's mission by Evelyn Whitaker
    "https://www.gutenberg.org/cache/epub/3230/pg3230.txt",   #The Counterpane Fairy by Katharine Pyle
    "https://www.gutenberg.org/cache/epub/36561/pg36561.txt", #The Widow Barnaby. Vol. 1 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/cache/epub/36562/pg36562.txt", #The Widow Barnaby. Vol. 2 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/cache/epub/36563/pg36563.txt", #The Widow Barnaby. Vol. 3 (of 3) by Frances Milton Trollope
    "https://www.gutenberg.org/cache/epub/36686/pg36686.txt", #The Vicar of Wrexhill by Frances Milton Trollope
    "https://www.gutenberg.org/cache/epub/33259/pg33259.txt", #The Day of His Youth by Alice Brown
    "https://www.gutenberg.org/cache/epub/76408/pg76408.txt", #Willy's travels on the railroad : Intended for young children by Mrs. Marcet
    "https://www.gutenberg.org/cache/epub/58002/pg58002.txt", #Bertha's Visit to Her Uncle in England; vol. 1 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/cache/epub/58003/pg58003.txt", #Bertha's Visit to Her Uncle in England; vol. 2 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/cache/epub/58004/pg58004.txt", #Bertha's Visit to Her Uncle in England; vol. 3 [of 3] by Mrs. Marcet
    "https://www.gutenberg.org/cache/epub/12361/pg12361.txt", #The Mother's Recompense, Volume 1 by Grace Aguilar
    "https://www.gutenberg.org/cache/epub/12362/pg12362.txt", #The Mother's Recompense, Volume 2 by Grace Aguilar
    "https://www.gutenberg.org/cache/epub/36648/pg36648.txt", #Home Influence: A Tale for Mothers and Daughters by Grace Aguilar
    "https://www.gutenberg.org/cache/epub/18387/pg18387.txt", #The Days of Bruce: A Story from Scottish History. Vol. 1 by Grace Aguilar
    "https://www.gutenberg.org/cache/epub/12725/pg12725.txt", #The Vale of Cedars; Or, The Martyr by Grace Aguilar
    "https://www.gutenberg.org/cache/epub/18418/pg18418.txt", #A Crooked Path: A Novel by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/47338/pg47338.txt", #Kate Vernon: A Tale. Vol. 1 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/53356/pg53356.txt", #Kate Vernon: A Tale. Vol. 2 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/53668/pg53668.txt", #Kate Vernon: A Tale. Vol. 3 (of 3) by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/49714/pg49714.txt", #At Bay by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/41740/pg41740.txt", #Ralph Wilton's weird by Mrs. Alexander
    "https://www.gutenberg.org/cache/epub/61804/pg61804.txt", #Sheer Off: A Tale by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/53581/pg53581.txt", #Flora by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/29863/pg29863.txt", #The Rambles of a Rat by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/73660/pg73660.txt", #The robbers' cave : A tale of Italy by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/25516/pg25516.txt", #The Crown of Success by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/35705/pg35705.txt", #The Spanish Cavalier: A Story of Seville by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/74306/pg74306.txt", #Life in the Eagle's Nest : A tale of Afghanistan by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/35533/pg35533.txt", #The Haunted Room: A Tale by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/60486/pg60486.txt", #Idols in the Heart: A Tale by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/71906/pg71906.txt", #The adopted son : or, illustrations of the Lord's prayer by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/73200/pg73200.txt", #The sailor's home : Or, the girdle of truth by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/60149/pg60149.txt", #Pride and His Prisoners by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/59619/pg59619.txt", #Beyond the Black Waters by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/61280/pg61280.txt", #The Young Pilgrim: A Tale Illustrative of "The Pilgrim's Progress" by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/65365/pg65365.txt", #The Story of a Needle by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/68179/pg68179.txt", #The triumph over Midian by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/73511/pg73511.txt", #The Hartley brothers : or, The Knights of Saint John by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/73275/pg73275.txt", #The battle of life : or, What is a Christian by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/72968/pg72968.txt", #Friend and foe : Or, the breastplate of righteousness by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/76281/pg76281.txt", #The wanderer in Africa : A tale illustrative of the thirty-second Psalm
    "https://www.gutenberg.org/cache/epub/73027/pg73027.txt", #Percival's picture gallery by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/77568/pg77568.txt", #The straight road is shortest and surest by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/74662/pg74662.txt", #The mirror and the bracelet : or, Little bullets from Batala by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/77916/pg77916.txt", #Dora's mistake : A story by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/71321/pg71321.txt", #The convict's child : or, the helmet of hope. by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/78512/pg78512.txt", #The golden fleece : or, Who wins the prize? by A. L. O. E.
    "https://www.gutenberg.org/cache/epub/62631/pg62631.txt", #Three Bright Girls: A Story of Chance and Mischance by Annie E. Armstrong
    "https://www.gutenberg.org/cache/epub/56819/pg56819.txt", #The Babes in the Basket; or, Daph and Her Charge by Sarah S. Baker
    "https://www.gutenberg.org/cache/epub/68677/pg68677.txt", #Timid Lucy by Sarah S. Baker
    "https://www.gutenberg.org/cache/epub/64320/pg64320.txt", #The Manchester Man by Mrs. G. Linnaeus Banks
    "https://www.gutenberg.org/cache/epub/38212/pg38212.txt", #The Making of William Edwards; or, The Story of the Bridge of Beauty by Banks
    "https://www.gutenberg.org/cache/epub/18957/pg18957.txt", #Strangers at Lisconnel by Jane Barlow
    "https://www.gutenberg.org/cache/epub/75492/pg75492.txt", #The Dancing Faun by Florence Farr
    "https://www.gutenberg.org/cache/epub/15315/pg15315.txt", #Gladys, the Reaper by Anne Beale
    "https://www.gutenberg.org/cache/epub/50751/pg50751.txt", #The Teacup Club by Elisa Armstrong Bengough
    "https://www.gutenberg.org/cache/epub/7963/pg7963.txt",   #The Eskdale Herd-boy by Mrs. Blackford
    "https://www.gutenberg.org/cache/epub/37533/pg37533.txt", #Bungay Castle: A Novel. v. 1/2 by Mrs. Bonhote
    "https://www.gutenberg.org/cache/epub/17191/pg17191.txt", #The Actress in High Life by Sue Petigru Bowen
    "https://www.gutenberg.org/cache/epub/41196/pg41196.txt", #Self-control: A Novel by Mary Brunton
    "https://www.gutenberg.org/cache/epub/38510/pg38510.txt", #Discipline by Mary Brunton
    "https://www.gutenberg.org/cache/epub/55744/pg55744.txt", #The Exclusives (vol. 1 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/55745/pg55745.txt", #The Exclusives (vol. 2 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/55746/pg55746.txt", #The Exclusives (vol. 3 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/56433/pg56433.txt", #The Manoeuvring Mother (vol. 1 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/56434/pg56434.txt", #The Manoeuvring Mother (vol. 2 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/56435/pg56435.txt", #The Manoeuvring Mother (vol. 3 of 3) by Lady Charlotte Campbell Bury
    "https://www.gutenberg.org/cache/epub/67669/pg67669.txt", #A Marriage in High Life, Volume I by Lady Scott
    "https://www.gutenberg.org/cache/epub/67670/pg67670.txt", #A Marriage in High Life, Volume II by Lady Scott
    "https://www.gutenberg.org/cache/epub/18777/pg18777.txt", #Ruth Arnold : or, The country cousin by Lucy Byerley
    "https://www.gutenberg.org/cache/epub/40659/pg40659.txt", #Materfamilias by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/37866/pg37866.txt", #A Humble Enterprise by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/38083/pg38083.txt", #A Mere Chance: A Novel. Vol. 1 by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/38084/pg38084.txt", #A Mere Chance: A Novel. Vol. 2 by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/38085/pg38085.txt", #A Mere Chance: A Novel. Vol. 3 by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/50476/pg50476.txt", #The Three Miss Kings: An Australian Story by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/73287/pg73287.txt", #In two years' time, Vol. 1 (of 2) by Ada Cambridge
    "https://www.gutenberg.org/cache/epub/18385/pg18385.txt", #Vera Nevill : or, Poor wisdom's chance by Mrs. H. Lovett Cameron
    "https://www.gutenberg.org/cache/epub/22214/pg22214.txt", #Molly Bawn by Duchess
    "https://www.gutenberg.org/cache/epub/35228/pg35228.txt", #Airy Fairy Lilian by Duchess
    "https://www.gutenberg.org/cache/epub/31825/pg31825.txt", #Portia; Or, By Passions Rocked by Duchess
    "https://www.gutenberg.org/cache/epub/35384/pg35384.txt", #Mrs. Geoffrey by Duchess
    "https://www.gutenberg.org/cache/epub/33312/pg33312.txt", #Faith and Unfaith: A Novel by Duchess
    "https://www.gutenberg.org/cache/epub/19175/pg19175.txt", #A Little Rebel: A Novel by Duchess
    "https://www.gutenberg.org/cache/epub/16053/pg16053.txt", #The Haunted Chamber: A Novel by Duchess
    "https://www.gutenberg.org/cache/epub/31492/pg31492.txt", #Rossmoyne by Duchess
    "https://www.gutenberg.org/cache/epub/55398/pg55398.txt", #Phyllis by Duchess
    "https://www.gutenberg.org/cache/epub/21641/pg21641.txt", #April's Lady: A Novel by Duchess
    "https://www.gutenberg.org/cache/epub/16137/pg16137.txt", #The Hoyden by Duchess
    "https://www.gutenberg.org/cache/epub/69494/pg69494.txt", #The professor's experiment: A novel, Vol. 1 (of 3) by Duchess
    "https://www.gutenberg.org/cache/epub/69495/pg69495.txt", #The professor's experiment: A novel, Vol. 2 (of 3) by Duchess
    "https://www.gutenberg.org/cache/epub/69496/pg69496.txt", #The professor's experiment: A novel, Vol. 3 (of 3) by Duchess
    "https://www.gutenberg.org/cache/epub/27839/pg27839.txt", #Only an Irish Girl by Duchess
    "https://www.gutenberg.org/cache/epub/27838/pg27838.txt", #A Bachelor's Dream by Duchess
    "https://www.gutenberg.org/cache/epub/68277/pg68277.txt", #The blood of the vampire by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78503/pg78503.txt", #A fatal silence, vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78031/pg78031.txt", #How they loved him, Vol. 1 (of 3) : A novel by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78111/pg78111.txt", #How they loved him, Vol. 2 (of 3) : A novel by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75726/pg75726.txt", #Driven to bay, Vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75727/pg75727.txt", #Driven to bay, Vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75728/pg75728.txt", #Driven to bay, Vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/76579/pg76579.txt", #The strange transfiguration of Hannah Stubbs by Florence Marryat
    "https://www.gutenberg.org/cache/epub/69286/pg69286.txt", #The Hampstead mystery: a novel. Volume 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/69217/pg69217.txt", #The Hampstead mystery: a novel. Volume 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/71035/pg71035.txt", #The Hampstead mystery: a novel. Volume 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75274/pg75274.txt", #A crown of shame, volume 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75275/pg75275.txt", #A crown of shame, volume 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/75276/pg75276.txt", #A crown of shame, volume 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/73972/pg73972.txt", #A bankrupt heart, Vol. 1 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/73973/pg73973.txt", #A bankrupt heart, Vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/73974/pg73974.txt", #A bankrupt heart, Vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78292/pg78292.txt", #A broken blossom vol. 1 of 3 by Florence Marryat
    "https://www.gutenberg.org/cache/epub/76780/pg76780.txt", #A broken blossom, vol. 2 of 3 by Florence Marryat
    "https://www.gutenberg.org/cache/epub/76781/pg76781.txt", #A broken blossom, vol. 3 of 3 by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78596/pg78596.txt", #A fatal silence, vol. 2 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/78598/pg78598.txt", #A fatal silence, vol. 3 (of 3) by Florence Marryat
    "https://www.gutenberg.org/cache/epub/25656/pg25656.txt", #The Mystery of a Turkish Bath by Rita
    "https://www.gutenberg.org/cache/epub/71164/pg71164.txt", #Two bad blue eyes by Rita
    "https://www.gutenberg.org/cache/epub/76994/pg76994.txt", #Neesby Court : or, Our pretty cousin by Ethel S. Cann
    "https://www.gutenberg.org/cache/epub/40083/pg40083.txt", #Mollie's Prince: A Novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/16080/pg16080.txt", #Uncle Max by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/28717/pg28717.txt", #Wee Wifie by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/28463/pg28463.txt", #Not Like Other Girls by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/22883/pg22883.txt", #Doctor Luttrell's First Patient by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/28651/pg28651.txt", #Our Bessie by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/35901/pg35901.txt", #Heriot's Choice: A Tale by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/6850/pg6850.txt",   #Esther : a book for girls by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/48228/pg48228.txt", #Averil by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/74805/pg74805.txt", #Queenie's whim, Volume 1 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/74806/pg74806.txt", #Queenie's whim, Volume 2 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/74807/pg74807.txt", #Queenie's whim, Volume 3 (of 3) : A novel by Rosa Nouchette Carey
    "https://www.gutenberg.org/cache/epub/63361/pg63361.txt", #Cottage Folk by Alice Vansittart Strettel Carr
    "https://www.gutenberg.org/cache/epub/63202/pg63202.txt", #Margaret Maliphant by Alice Vansittart Strettel Carr
    "https://www.gutenberg.org/cache/epub/63418/pg63418.txt", #Poor Blossom: The Story of a Horse by Edith Carrington
    "https://www.gutenberg.org/cache/epub/43449/pg43449.txt", #Mrs. Severn: A Novel, Vol. 1 (of 3) by Mary Elizabeth Carter
    "https://www.gutenberg.org/cache/epub/38525/pg38525.txt", #The Sylph, Volume I and II by Duchess of Devonshire Georgiana Spencer Cavendish
    "https://www.gutenberg.org/cache/epub/15799/pg15799.txt", #Walter Harland : or, Memories of the past by Harriet S. Caswell
    "https://www.gutenberg.org/cache/epub/6909/pg6909.txt",   #Old Caravan Days by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/41273/pg41273.txt", #The Story of Tonty by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/18631/pg18631.txt", #The Lady of Fort St. John by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/50418/pg50418.txt", #The Romance of Dollard by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/18423/pg18423.txt", #Old Kaskaskia by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/76984/pg76984.txt", #Rocky Fork by Mary Hartwell Catherwood
    "https://www.gutenberg.org/cache/epub/19020/pg19020.txt", #The Danvers Jewels, and Sir Charles Danvers by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/14885/pg14885.txt", #Red Pottage by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/40408/pg40408.txt", #A Devotee: An Episode in the Life of a Butterfly by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/37973/pg37973.txt", #Diana Tempest, Volume I by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/37974/pg37974.txt", #Diana Tempest, Volume II by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/37975/pg37975.txt", #Diana Tempest, Volume III by Mary Cholmondeley
    "https://www.gutenberg.org/cache/epub/41329/pg41329.txt", #Mrs. Dorriman: A Novel. Volume 1 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/cache/epub/41330/pg41330.txt", #Mrs. Dorriman: A Novel. Volume 2 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/cache/epub/41331/pg41331.txt", #Mrs. Dorriman: A Novel. Volume 3 of 3 by Mrs. Henry Wayland Chetwynd
    "https://www.gutenberg.org/cache/epub/8151/pg8151.txt",   #Miss Merivale's Mistake by Mrs. Henry Clarke
    "https://www.gutenberg.org/cache/epub/38791/pg38791.txt", #The Bushranger's Secret by Mrs. Henry Clarke
    "https://www.gutenberg.org/cache/epub/71769/pg71769.txt", #A tragedy of love and hate : or, a woman's vow by Bertha M. Clay
    "https://www.gutenberg.org/cache/epub/22916/pg22916.txt", #Left at home : or, The heart's resting place by Mary L. Code
    "https://www.gutenberg.org/cache/epub/75403/pg75403.txt", #Aunt Anne, Vol. 1 (of 2) by Mrs. W. K. Clifford
    "https://www.gutenberg.org/cache/epub/75404/pg75404.txt", #Aunt Anne, Vol. 2 (of 2) by Mrs. W. K. Clifford
    "https://www.gutenberg.org/cache/epub/42408/pg42408.txt", #Growing Up: A Story of the Girlhood of Judith Mackenzie by Mrs. Nathaniel Conklin
    "https://www.gutenberg.org/cache/epub/10322/pg10322.txt", #Miss Prudence: A Story of Two Girls' Lives. by Mrs. Nathaniel Conklin
    "https://www.gutenberg.org/cache/epub/37003/pg37003.txt", #Tessa Wadsworth's Discipline: A Story of the Development of a Young Girl's Life
    "https://www.gutenberg.org/cache/epub/1927/pg1927.txt",   #Elinor Wyllys; Or, The Young Folk of Longbridge: A Tale. Volume 1 by Susan Fenimore Cooper
    "https://www.gutenberg.org/cache/epub/1928/pg1928.txt",   #Elinor Wyllys; Or, The Young Folk of Longbridge: A Tale. Volume 2 by Susan Fenimore Cooper
    "https://www.gutenberg.org/cache/epub/62824/pg62824.txt", #When the Sea Gives Up Its Dead: A Thrilling Detective Story by Mrs. George Corbett
    "https://www.gutenberg.org/cache/epub/56876/pg56876.txt", #New Amazonia: A Foretaste of the Future by Mrs. George Corbett
    "https://www.gutenberg.org/cache/epub/58082/pg58082.txt", #The Adventures of an Ugly Girl by Mrs. George Corbett
    "https://www.gutenberg.org/cache/epub/30498/pg30498.txt", #Two maiden aunts by Mary H. Debenham
    "https://www.gutenberg.org/cache/epub/65018/pg65018.txt", #A Fool in Spots by Hallie Erminie Rives
    "https://www.gutenberg.org/cache/epub/68207/pg68207.txt", #As the hart panteth by Hallie Erminie Rives
    "https://www.gutenberg.org/cache/epub/68586/pg68586.txt", #Smoking flax by Hallie Erminie Rives
    "https://www.gutenberg.org/cache/epub/54093/pg54093.txt", #A Valiant Ignorance; vol. 1 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/cache/epub/54094/pg54094.txt", #A Valiant Ignorance; vol. 2 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/cache/epub/55550/pg55550.txt", #A Valiant Ignorance; vol. 3 of 3 by Mary Angela Dickens
    "https://www.gutenberg.org/cache/epub/67437/pg67437.txt", #Dr. Paull's Theory: A Romance by Alice M. Diehl
    "https://www.gutenberg.org/cache/epub/65755/pg65755.txt", #Jill, Vol. 1 (of 2) by E. A. Dillwyn
    "https://www.gutenberg.org/cache/epub/65758/pg65758.txt", #Jill, Vol. 2 (of 2) by E. A. Dillwyn
    "https://www.gutenberg.org/cache/epub/28237/pg28237.txt", #A Vanished Hand by Sarah Doudney
    "https://www.gutenberg.org/cache/epub/73473/pg73473.txt", #Louie's married life by Sarah Doudney
    "https://www.gutenberg.org/cache/epub/54596/pg54596.txt", #Nelly Channell by Sarah Doudney
    "https://www.gutenberg.org/cache/epub/56513/pg56513.txt", #The Simple Adventures of a Memsahib by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/45925/pg45925.txt", #An American Girl in London by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/15966/pg15966.txt", #A Voyage of Consolation by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/4547/pg4547.txt",   #The Story of Sonny Sahib by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/18051/pg18051.txt", #Hilda: A Story of Calcutta by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/5102/pg5102.txt",   #The Path of a Star by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/53036/pg53036.txt", #His Honour, and a Lady by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/14490/pg14490.txt", #A Daughter of To-Day by Sara Jeannette Duncan
    "https://www.gutenberg.org/cache/epub/20080/pg20080.txt", #Little Pollie : or, A bunch of violets by Gertrude P. Dyer
    "https://www.gutenberg.org/cache/epub/48260/pg48260.txt", #Geoffrey the Lollard by Frances Eastwood
    "https://www.gutenberg.org/cache/epub/12442/pg12442.txt", #In the Days of My Youth: A Novel by Amelia B. Edwards
    "https://www.gutenberg.org/cache/epub/8383/pg8383.txt",   #Monsieur Maurice by Amelia B. Edwards
    "https://www.gutenberg.org/cache/epub/37707/pg37707.txt", #A Night on the Borders of the Black Forest by Amelia B. Edwards
    "https://www.gutenberg.org/cache/epub/67733/pg67733.txt", #A Girton Girl by Annie Edwards
    "https://www.gutenberg.org/cache/epub/43077/pg43077.txt", #A Clerk of Oxford, and His Adventures in the Barons' War by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/70089/pg70089.txt", #Drifted ashore; or, a child without a name by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/42230/pg42230.txt", #Esther's Charge: A Story for Girls by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/15958/pg15958.txt", #French and English: A Story of the Struggle in America by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/54994/pg54994.txt", #Squib and His Friends by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/13227/pg13227.txt", #The Lord of Dynevor: A Tale of the Times of Edward the First by Everett-Green
    "https://www.gutenberg.org/cache/epub/13404/pg13404.txt", #Tom Tufton's Travels by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/15670/pg15670.txt", #The Secret Chamber at Chad by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/68596/pg68596.txt", #Eustace Marchmont: A friend of the people by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/16654/pg16654.txt", #The Lost Treasure of Trevlyn: A Story of the Days of the Gunpowder Plot
    "https://www.gutenberg.org/cache/epub/13183/pg13183.txt", #In the Days of Chivalry: A Tale of the Times of the Black Prince by Everett-Green
    "https://www.gutenberg.org/cache/epub/54940/pg54940.txt", #Monica: A Novel, Volume 1 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/54941/pg54941.txt", #Monica: A Novel, Volume 2 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/54942/pg54942.txt", #Monica: A Novel, Volume 3 (of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/63182/pg63182.txt", #Pat the Lighthouse Boy by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/70305/pg70305.txt", #Torwood's trust : A novel (Vol. 1 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/70306/pg70306.txt", #Torwood's trust : A novel (Vol. 2 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/70307/pg70307.txt", #Torwood's trust : A novel (Vol. 3 of 3) by Evelyn Everett-Green
    "https://www.gutenberg.org/cache/epub/19360/pg19360.txt", #Six to Sixteen: A Story for Girls by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/5601/pg5601.txt",   #Jan of the Windmill: A Story of the Plains by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/17772/pg17772.txt", #Mrs. Overtheway's Remembrances by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/18077/pg18077.txt", #We and the World: A Book for Boys. Part I by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/18156/pg18156.txt", #We and the World: A Book for Boys. Part II by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/19859/pg19859.txt", #A Flat Iron for a Farthing; or, Some Passages in the Life of an only Son by Ewing
    "https://www.gutenberg.org/cache/epub/33880/pg33880.txt", #The Land of Lost Toys by Juliana Horatia Ewing
    "https://www.gutenberg.org/cache/epub/69638/pg69638.txt", #Nineteen hundred? A forecast and a story by Marianne Farningham
    "https://www.gutenberg.org/cache/epub/63121/pg63121.txt", #True Love: A Story of English Domestic Life by Sarah E. Farro
    "https://www.gutenberg.org/cache/epub/9963/pg9963.txt",   #Elsie's Girlhood by Martha Finley
    "https://www.gutenberg.org/cache/epub/6440/pg6440.txt",   #Elsie Dinsmore by Martha Finley
    "https://www.gutenberg.org/cache/epub/14875/pg14875.txt", #Elsie's children by Martha Finley
    "https://www.gutenberg.org/cache/epub/17496/pg17496.txt", #Elsie at Home by Martha Finley
    "https://www.gutenberg.org/cache/epub/14874/pg14874.txt", #Elsie's Womanhood by Martha Finley
    "https://www.gutenberg.org/cache/epub/18058/pg18058.txt", #Elsie's Vacation and After Events by Martha Finley
    "https://www.gutenberg.org/cache/epub/45944/pg45944.txt", #Elsie Yachting with the Raymonds by Martha Finley
    "https://www.gutenberg.org/cache/epub/45963/pg45963.txt", #Mildred at Home: With Something About Her Relatives and Friends. by Martha Finley
    "https://www.gutenberg.org/cache/epub/45651/pg45651.txt", #Mildred and Elsie by Martha Finley
    "https://www.gutenberg.org/cache/epub/48249/pg48249.txt", #Signing the Contract, and What It Cost by Martha Finley
    "https://www.gutenberg.org/cache/epub/46010/pg46010.txt", #Elsie's Journey on Inland Waters by Martha Finley
    "https://www.gutenberg.org/cache/epub/46250/pg46250.txt", #The Thorn in the Nest by Martha Finley
    "https://www.gutenberg.org/cache/epub/14280/pg14280.txt", #Holidays at Roselands by Martha Finley
    "https://www.gutenberg.org/cache/epub/46317/pg46317.txt", #Ella Clinton; or, By Their Fruits Ye Shall Know Them by Martha Finley
    "https://www.gutenberg.org/cache/epub/14534/pg14534.txt", #Christmas with Grandma Elsie by Martha Finley
    "https://www.gutenberg.org/cache/epub/14488/pg14488.txt", #Elsie's Kith and Kin by Martha Finley
    "https://www.gutenberg.org/cache/epub/14566/pg14566.txt", #Elsie's Motherhood by Martha Finley
    "https://www.gutenberg.org/cache/epub/32225/pg32225.txt", #Elsie at Viamede by Martha Finley
    "https://www.gutenberg.org/cache/epub/46537/pg46537.txt", #Mildred at Roselands by Martha Finley
    "https://www.gutenberg.org/cache/epub/42870/pg42870.txt", #Mildred Keith by Martha Finley
    "https://www.gutenberg.org/cache/epub/48356/pg48356.txt", #Elsie at Ion by Martha Finley
    "https://www.gutenberg.org/cache/epub/14910/pg14910.txt", #Elsie at the World's Fair by Martha Finley
    "https://www.gutenberg.org/cache/epub/38353/pg38353.txt", #Elsie's Widowhood by Martha Finley
    "https://www.gutenberg.org/cache/epub/14379/pg14379.txt", #Elsie at Nantucket by Martha Finley
    "https://www.gutenberg.org/cache/epub/46437/pg46437.txt", #The Tragedy of Wild River Valley by Martha Finley
    "https://www.gutenberg.org/cache/epub/38978/pg38978.txt", #Mildred's New Daughter by Martha Finley
    "https://www.gutenberg.org/cache/epub/13379/pg13379.txt", #The Two Elsies by Martha Finley
    "https://www.gutenberg.org/cache/epub/14883/pg14883.txt", #Grandmother Elsie by Martha Finley
    "https://www.gutenberg.org/cache/epub/67184/pg67184.txt", #Elsie and the Raymonds by Martha Finley
    "https://www.gutenberg.org/cache/epub/67309/pg67309.txt", #Elsie's Friends at Woodburn by Martha Finley
    "https://www.gutenberg.org/cache/epub/32163/pg32163.txt", #Elsie on the Hudson by Martha Finley
    "https://www.gutenberg.org/cache/epub/67058/pg67058.txt", #Mildred's Married Life, and a Winter with Elsie Dinsmore by Martha Finley
    "https://www.gutenberg.org/cache/epub/32103/pg32103.txt", #Elsie in the South by Martha Finley
    "https://www.gutenberg.org/cache/epub/52572/pg52572.txt", #Stories of a governess by Annie Fisler
    "https://www.gutenberg.org/cache/epub/2950/pg2950.txt",   #The Midnight Queen by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/19512/pg19512.txt", #Kate Danton, or, Captain Danton's Daughters: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/41672/pg41672.txt", #A Changed Heart: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/35462/pg35462.txt", #Sharing Her Crime: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/15875/pg15875.txt", #The Unseen Bridegroom; Or, Wedded For a Week by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/33664/pg33664.txt", #Norine's Revenge, and, Sir Noel's Heir by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/7063/pg7063.txt",   #A Terrible Secret: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/43489/pg43489.txt", #The Gypsy Queen's Vow by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/35035/pg35035.txt", #The Actress' Daughter: A Novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/72860/pg72860.txt", #The queen of the isle : A novel by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/15317/pg15317.txt", #The Baronet's Bride; Or, A Woman's Vengeance by May Agnes Fleming
    "https://www.gutenberg.org/cache/epub/29219/pg29219.txt", #The first violin: A novel by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/76077/pg76077.txt", #Probation : a novel by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/69428/pg69428.txt", #The Wellfields: A novel. Vol. 1 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/69498/pg69498.txt", #The Wellfields: A novel. Vol. 2 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/69489/pg69489.txt", #The Wellfields: A novel. Vol. 3 of 3 by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/75051/pg75051.txt", #Borderland : a country-town chronicle by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/76215/pg76215.txt", #Oriole's daughter, a novel, Volume 1 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/76220/pg76220.txt", #Oriole's daughter, a novel, Volume 2 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/76769/pg76769.txt", #Oriole's daughter, a novel, Volume 3 (of 3) by Jessie Fothergill
    "https://www.gutenberg.org/cache/epub/74380/pg74380.txt", #Concerning Isabel Carnaby by Ellen Thorneycroft Fowler
    "https://www.gutenberg.org/cache/epub/52243/pg52243.txt", #Daughters of Belgravia; vol. 1 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/cache/epub/52505/pg52505.txt", #Daughters of Belgravia; vol. 2 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/cache/epub/52606/pg52606.txt", #Daughters of Belgravia; vol. 3 of 3 by Mrs. Alexander Fraser
    "https://www.gutenberg.org/cache/epub/14118/pg14118.txt", #Legend of Moulin Huet by Lizzie A. Freeth
    "https://www.gutenberg.org/cache/epub/73389/pg73389.txt", #Miss Con by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/71978/pg71978.txt", #Old comrades by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/74626/pg74626.txt", #Everybody's business by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/70919/pg70919.txt", #Miles Murchison by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/72933/pg72933.txt", #Miss Devereux, spinster by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/73910/pg73910.txt", #The Andersons : Brother and sister by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/75102/pg75102.txt", #Nigel Browning by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/78624/pg78624.txt", #Life-tangles : or, The journal of Rhoda Frith by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/73596/pg73596.txt", #The old house in the city : Or, not forsaken by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/70740/pg70740.txt", #The Dalrymples by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/76696/pg76696.txt", #Little Eyebright and her pund o' care by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/71192/pg71192.txt", #Five thousand pounds by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/78795/pg78795.txt", #Number Three, Winifred Place by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/71132/pg71132.txt", #A quiet valley by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/76528/pg76528.txt", #Miss Primrose by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/71133/pg71133.txt", #Won at last : or, Mrs. Briscoe's nephews by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/73955/pg73955.txt", #Marigold's decision by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/73528/pg73528.txt", #Ready, aye ready! by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/70292/pg70292.txt", #Least said, soonest mended by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/71381/pg71381.txt", #Daisy of "Old Meadow." by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/78805/pg78805.txt", #Willie and Lucy abroad by Agnes Giberne
    "https://www.gutenberg.org/cache/epub/18991/pg18991.txt", #The Late Miss Hollingford by Rosa M. Gilbert
    "https://www.gutenberg.org/cache/epub/15538/pg15538.txt", #Hetty Gray; or, Nobody's bairn by Rosa M. Gilbert
    "https://www.gutenberg.org/cache/epub/77023/pg77023.txt", #Stick to the raft by Mrs. George Gladstone
    "https://www.gutenberg.org/cache/epub/76233/pg76233.txt", #Waiting for sailing orders : Fisher-life at the Land's End. by Gladstone
    "https://www.gutenberg.org/cache/epub/77762/pg77762.txt", #Tom Gillies : the knots he tied and untied by Mrs. George Gladstone
    "https://www.gutenberg.org/cache/epub/71753/pg71753.txt", #College girls by Abbe Carter Goodloe
    "https://www.gutenberg.org/cache/epub/26186/pg26186.txt", #When the Birds Begin to Sing by Winifred Graham
    "https://www.gutenberg.org/cache/epub/8676/pg8676.txt",   #The Heavenly Twins by Sarah Grand
    "https://www.gutenberg.org/cache/epub/28088/pg28088.txt", #The Beth Book by Sarah Grand
    "https://www.gutenberg.org/cache/epub/6855/pg6855.txt",   #Ideala by Sarah Grand
    "https://www.gutenberg.org/cache/epub/66280/pg66280.txt", #An Uncrowned King: A Romance of High Politics by Sydney C. Grier
    "https://www.gutenberg.org/cache/epub/66115/pg66115.txt", #His Excellency's English Governess by Sydney C. Grier
    "https://www.gutenberg.org/cache/epub/66325/pg66325.txt", #A Crowned Queen: The Romance of a Minister of State by Sydney C. Grier
    "https://www.gutenberg.org/cache/epub/78044/pg78044.txt", #Claribel : or, Rest at last by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/79640/pg79640.txt", #Myra Sherwood's cross, and how she bore it by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76596/pg76596.txt", #Winifred : or, An English maiden in the seventeenth century by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77348/pg77348.txt", #The sign of the cross : or, Edah Champlin by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/71876/pg71876.txt", #The Fairchilds : or, "Do what you can" by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/79094/pg79094.txt", #Kitty Maynard : or, "To obey is better than sacrifice." by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/72426/pg72426.txt", #Lady Rosamond's book : or, Dawnings of light by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/72826/pg72826.txt", #The foster-sisters : A story in the days of Wesley and Whitfield by Guernsey
    "https://www.gutenberg.org/cache/epub/77220/pg77220.txt", #Tabby's travels : or the holiday adventures of a kitten by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/75471/pg75471.txt", #Rhoda's education : or, Too much of a good thing. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/73099/pg73099.txt", #The hidden treasure : or, Found at last by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/72722/pg72722.txt", #Loveday's history : A tale of many changes by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/74888/pg74888.txt", #No talent, and Phil's pansies by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77161/pg77161.txt", #Sophie Kennedy's experience : or, The stepmother by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76970/pg76970.txt", #The orphan nieces : or, Duty and inclination by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/71244/pg71244.txt", #Nelly : or, The best inheritance. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77799/pg77799.txt", #The mission-box : or, Doing good and getting good by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76918/pg76918.txt", #Lady Betty's governess : or, The Corbet chronicles by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76232/pg76232.txt", #Abbey : or, Taking it easy by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/74189/pg74189.txt", #Guy Falconer : or, The chronicles of the old Moat House by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/71950/pg71950.txt", #The red plant by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76760/pg76760.txt", #On the mountain : or, Lost and found by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/74849/pg74849.txt", #The Christmas earnings : Or, Ethel Fletcher's temptation by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/75191/pg75191.txt", #Opposite neighbours : or, The two lives, and their end by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77450/pg77450.txt", #Upward and onward : or, The history of Rob. Merritt by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/76453/pg76453.txt", #Through unknown ways : An Old-World story by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/75954/pg75954.txt", #The Widow Davis and the young milliners : A story for young ladies by Guernsey
    "https://www.gutenberg.org/cache/epub/75576/pg75576.txt", #The old Stanfield house : or, The sin of covetousness by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/79054/pg79054.txt", #Oldham : or, Beside all waters by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/73365/pg73365.txt", #The Chevalier's daughter : or, An exile for the truth by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/71823/pg71823.txt", #Percy's holidays : or, borrowing trouble. by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/75338/pg75338.txt", #The heiress of McGregor : or, Living for self by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/72021/pg72021.txt", #The dark night : or, The fear of man bringeth a snare by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77998/pg77998.txt", #Homes made and marred : a book for working men and their wives. by Guernsey
    "https://www.gutenberg.org/cache/epub/75955/pg75955.txt", #Lolla : or,The sin of greediness by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77219/pg77219.txt", #Kitty's Christmas tree : or, the net of the flatterer by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/74876/pg74876.txt", #Lady Lucy's secret : or, the gold thimble by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/77449/pg77449.txt", #Ethel's trial : in becoming a missionary by Lucy Ellen Guernsey
    "https://www.gutenberg.org/cache/epub/74428/pg74428.txt", #Straight forward; or, walking in the light : a story for school girls of all…
    "https://www.gutenberg.org/cache/epub/13314/pg13314.txt", #Barford Abbey, a Novel: In a Series of Letters by Mrs. Gunning
    "https://www.gutenberg.org/cache/epub/28074/pg28074.txt", #The Buccaneer: A Tale by Mrs. S. C. Hall
    "https://www.gutenberg.org/cache/epub/50078/pg50078.txt", #The Forlorn Hope: A Tale of Old Chelsea by Mrs. S. C. Hall
    "https://www.gutenberg.org/cache/epub/43743/pg43743.txt", #Munster Village by Lady Mary Hamilton
    "https://www.gutenberg.org/cache/epub/36880/pg36880.txt", #Niece Catherine by Mary Hampden
    "https://www.gutenberg.org/cache/epub/12476/pg12476.txt", #Ships that pass in the night by Beatrice Harraden
    "https://www.gutenberg.org/cache/epub/37296/pg37296.txt", #Samboe; or, The African Boy by Mary Ann Hedge
    "https://www.gutenberg.org/cache/epub/78540/pg78540.txt", #A visit to the elephant by Mary Ann Hedge
    "https://www.gutenberg.org/cache/epub/75351/pg75351.txt", #Won over : The story of a boy's life by Nellie Hellis
    "https://www.gutenberg.org/cache/epub/74581/pg74581.txt", #Left with a trust by Nellie Hellis
    "https://www.gutenberg.org/cache/epub/76454/pg76454.txt", #Little King Davie : or, "Kings and priests unto God" by Nellie Hellis
    "https://www.gutenberg.org/cache/epub/15982/pg15982.txt", #Woman As She Should Be; Or, Agnes Wiltshire by Mary E. Herbert
    "https://www.gutenberg.org/cache/epub/19936/pg19936.txt", #Willie the Waif by Minie Herbert
    "https://www.gutenberg.org/cache/epub/21975/pg21975.txt", #The Barbadoes Girl: A Tale for Young People by Mrs. Hofland
    "https://www.gutenberg.org/cache/epub/19702/pg19702.txt", #The Rector of St. Mark's by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/15321/pg15321.txt", #Tracy Park: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/15275/pg15275.txt", #Bessie's Fortune: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/12835/pg12835.txt", #'Lena Rivers by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/40702/pg40702.txt", #Gretchen: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/12104/pg12104.txt", #Ethelyn's Mistake by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/13878/pg13878.txt", #The English Orphans; Or, A Home in the New World by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/14089/pg14089.txt", #Homestead on the Hillside by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70808/pg70808.txt", #Edith Lyle : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/4721/pg4721.txt",   #Darkness and Daylight: A Novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/11280/pg11280.txt", #Maggie Miller: The Story of Old Hagar's Secret by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70234/pg70234.txt", #Hugh Worthington : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/3619/pg3619.txt",   #Cousin Maude by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/6352/pg6352.txt",   #Dora Deane; Or, The East India Uncle by Mary Jane Holmes
    # When cleaning 69785, keep West Lawn only. The Rector of St. Mark's is also in 19702.
    "https://www.gutenberg.org/cache/epub/69785/pg69785.txt", #West Lawn, and The rector of St. Mark's by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/69870/pg69870.txt", #Rose Mather: A tale by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/37476/pg37476.txt", #Jessie Graham by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/16150/pg16150.txt", #Miss McDonald by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/37467/pg37467.txt", #Daisy Thornton by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70870/pg70870.txt", #Marian Grey : or, The heiress of Redstone Hall by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/74902/pg74902.txt", #Madeline by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70473/pg70473.txt", #Forrest House : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70474/pg70474.txt", #Queenie Hetherton by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70163/pg70163.txt", #Millbank; or, Roger Irving's ward. A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70883/pg70883.txt", #Doctor Hathern's daughters : A story of Virginia, in four parts by Holmes
    "https://www.gutenberg.org/cache/epub/70986/pg70986.txt", #Mildred : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/79070/pg79070.txt", #Meadow Brook by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/69954/pg69954.txt", #The Cameron pride; or, purified by suffering : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70021/pg70021.txt", #Edna Browning; or, the Leighton homestead. A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70185/pg70185.txt", #Chateau d'Or, Norah, and Kitty Craig by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/75309/pg75309.txt", #Paul Ralston : A novel by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70966/pg70966.txt", #The Tracy diamonds by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/70191/pg70191.txt", #Glen's Creek by Mary Jane Holmes
    "https://www.gutenberg.org/cache/epub/28040/pg28040.txt", #Robin Tremayne by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23276/pg23276.txt", #The White Rose of Langley by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/25834/pg25834.txt", #It Might Have Been: The Story of the Gunpowder Plot by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23766/pg23766.txt", #Out in the Forty-Five by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/25691/pg25691.txt", #Joyce Morrell's Harvest by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/21235/pg21235.txt", #The Maidens' Lodge; or, None of Self and All of Thee by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/27958/pg27958.txt", #In Convent Walls by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/27962/pg27962.txt", #One Snowy Night by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/22942/pg22942.txt", #Clare Avery: A Story of the Spanish Armada by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23120/pg23120.txt", #The King's Daughters by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23623/pg23623.txt", #The White Lady of Hazelwood: A Tale of the Fourteenth Century by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/44463/pg44463.txt", #Red and White: A Tale of the Wars of the Roses by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23187/pg23187.txt", #Mistress Margery by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23122/pg23122.txt", #The Well in the Desert by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/44464/pg44464.txt", #Under One Sceptre, or Mortimer's Mission: The Story of the Lord of the Marches
    "https://www.gutenberg.org/cache/epub/24085/pg24085.txt", #Earl Hubert's Daughter by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/44115/pg44115.txt", #Lady Sybil's Choice: A Tale of the Crusades by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23119/pg23119.txt", #A Forgotten Hero; Or, Not for Him by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/23121/pg23121.txt", #Our Little Lady by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/24105/pg24105.txt", #For the Master's Sake: A Story of the Days of Queen Mary by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/21234/pg21234.txt", #The Gold that Glitters by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/69096/pg69096.txt", #Ashcliffe Hall: A tale of the last century by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/21233/pg21233.txt", #"All's Well"; or, Alice's Victory by Emily Sarah Holt
    "https://www.gutenberg.org/cache/epub/72560/pg72560.txt", #Sink or swim? : a novel; vol. 1/3 by Mrs. Houstoun
    "https://www.gutenberg.org/cache/epub/72561/pg72561.txt", #Sink or swim? : a novel; vol. 2/3 by Mrs. Houstoun
    "https://www.gutenberg.org/cache/epub/72562/pg72562.txt", #Sink or swim? : a novel; vol. 3/3 by Mrs. Houstoun
    "https://www.gutenberg.org/cache/epub/64405/pg64405.txt", #Lady Maclairn, the victim of villany : A novel, volume 1 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/cache/epub/71165/pg71165.txt", #Lady Maclairn, the victim of villany : A novel, volume 2 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/cache/epub/71396/pg71396.txt", #Lady Maclairn, the victim of villany : A novel, volume 3 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/cache/epub/71673/pg71673.txt", #Lady Maclairn, the victim of villany : A novel, volume 4 (of 4) by Mrs. Hunter
    "https://www.gutenberg.org/cache/epub/73786/pg73786.txt", #Mabel Wynn : or, "Those boys" by Faye Huntington
    "https://www.gutenberg.org/cache/epub/12303/pg12303.txt", #Fated to Be Free: A Novel by Jean Ingelow
    "https://www.gutenberg.org/cache/epub/22002/pg22002.txt", #A Simple Story by Mrs. Inchbald
    "https://www.gutenberg.org/cache/epub/3787/pg3787.txt",   #Nature and Art by Mrs. Inchbald
    "https://www.gutenberg.org/cache/epub/70138/pg70138.txt", #Wanderings of a beauty : A tale of the real and the ideal by Mrs. Edwin James
    "https://www.gutenberg.org/cache/epub/37908/pg37908.txt", #Adeline Mowbray; or, The Mother and Daughter by Amelia Opie
    "https://www.gutenberg.org/cache/epub/35294/pg35294.txt", #A Wife's Duty: A Tale by Amelia Opie
    "https://www.gutenberg.org/cache/epub/40180/pg40180.txt", #A Woman's Love by Amelia Opie
    "https://www.gutenberg.org/cache/epub/49621/pg49621.txt", #The Father and Daughter: A Tale, in Prose by Amelia Opie
    "https://www.gutenberg.org/cache/epub/68607/pg68607.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 1
    "https://www.gutenberg.org/cache/epub/68608/pg68608.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 2
    "https://www.gutenberg.org/cache/epub/72264/pg72264.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 3
    "https://www.gutenberg.org/cache/epub/72343/pg72343.txt", #Don Sebastian : or, The house of the Braganza: An historical romance. vol. 4
    "https://www.gutenberg.org/cache/epub/74536/pg74536.txt", #William Sedley : or, the evil day deferred by Mary Ann Kilner
    "https://www.gutenberg.org/cache/epub/29725/pg29725.txt", #The Fairchild Family by Mary Martha Sherwood
    "https://www.gutenberg.org/cache/epub/12315/pg12315.txt", #Shanty the Blacksmith; a Tale of Other Times by Mary Martha Sherwood
    "https://www.gutenberg.org/cache/epub/34181/pg34181.txt", #Irene Iddesleigh by Amanda McKittrick Ros
    "https://www.gutenberg.org/cache/epub/18049/pg18049.txt", #The Diary of an Ennuyée by Mrs. Jameson
    "https://www.gutenberg.org/cache/epub/17681/pg17681.txt", #Lippa : a novel by Beatrice Kemp
    "https://www.gutenberg.org/cache/epub/68754/pg68754.txt", #Glenarvon, Volume 1 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/cache/epub/68773/pg68773.txt", #Glenarvon, Volume 2 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/cache/epub/68776/pg68776.txt", #Glenarvon, Volume 3 (of 3) by Lady Caroline Lamb
    "https://www.gutenberg.org/cache/epub/58443/pg58443.txt", #Grania, The Story of an Island (Complete) by Emily Lawless
    "https://www.gutenberg.org/cache/epub/21797/pg21797.txt", #A sailor's lass by Emma Leslie
    "https://www.gutenberg.org/cache/epub/19136/pg19136.txt", #Hayslope Grange: A Tale of the Civil War by Emma Leslie
    "https://www.gutenberg.org/cache/epub/20307/pg20307.txt", #Kate's ordeal by Emma Leslie
    "https://www.gutenberg.org/cache/epub/61457/pg61457.txt", #Charley's Log: A Story of Schoolboy Life by Emma Leslie
    "https://www.gutenberg.org/cache/epub/74190/pg74190.txt", #The seed she sowed : A tale of the great dock strike. by Emma Leslie
    "https://www.gutenberg.org/cache/epub/76694/pg76694.txt", #Hidden seed : or A year in a girl's life by Emma Leslie
    "https://www.gutenberg.org/cache/epub/73829/pg73829.txt", #Elsie's scholarship : and why she surrendered it by Emma Leslie
    "https://www.gutenberg.org/cache/epub/48742/pg48742.txt", #The Missionary: An Indian Tale; vol. I by Lady Sydney Morgan
    "https://www.gutenberg.org/cache/epub/48743/pg48743.txt", #The Missionary: An Indian Tale; vol. II by Lady Sydney Morgan
    "https://www.gutenberg.org/cache/epub/48744/pg48744.txt", #The Missionary: An Indian Tale; vol. III by Lady Sydney Morgan
    "https://www.gutenberg.org/cache/epub/54683/pg54683.txt", #The Wild Irish Girl: A National Tale by Lady Sydney Morgan
    "https://www.gutenberg.org/cache/epub/21443/pg21443.txt", #Vesty of the Basins by Sarah Pratt McLean Greene
    "https://www.gutenberg.org/cache/epub/19708/pg19708.txt", #Cape Cod Folks by Sarah Pratt McLean Greene
    "https://www.gutenberg.org/cache/epub/26050/pg26050.txt", #A Description of Millenium Hall by Sarah Scott
    "https://www.gutenberg.org/cache/epub/74636/pg74636.txt", #A daughter of strife by Jane Helen Findlater
    # Excluded because Olinda's Adventures by Catharine Trotter (Gutenberg 37218) was first published in 1693.
    "https://www.gutenberg.org/cache/epub/31869/pg31869.txt", #The Lamplighter by Maria S. Cummins
    "https://www.gutenberg.org/cache/epub/12431/pg12431.txt", #The Coquette, or, The History of Eliza Wharton by Hannah Webster Foster
    "https://www.gutenberg.org/cache/epub/55558/pg55558.txt", #The Boarding School; Lessons of a Preceptress to Her Pupils by Foster
    "https://www.gutenberg.org/cache/epub/74683/pg74683.txt", #A dangerous friend : or, Tom's three months in London. by Emma Leslie
    "https://www.gutenberg.org/cache/epub/73098/pg73098.txt", #A gypsy against her will : or, Worth her weight in gold by Emma Leslie
    "https://www.gutenberg.org/cache/epub/74703/pg74703.txt", #Milly's errand : or, Saved to save by Emma Leslie
    "https://www.gutenberg.org/cache/epub/71477/pg71477.txt", #Brave Bessie Westland : A story of Quaker persecution by Emma Leslie
    "https://www.gutenberg.org/cache/epub/73792/pg73792.txt", #Eric, a waif : A story of last century by Emma Leslie
    "https://www.gutenberg.org/cache/epub/35526/pg35526.txt", #Cora and The Doctor; or, Revelations of A Physician's Wife by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/23683/pg23683.txt", #Bertie's Home; or, the Way to be Happy by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33811/pg33811.txt", #The Pearl of Love; or, Josey's Gift by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/28682/pg28682.txt", #Minnie's Pet Cat by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26619/pg26619.txt", #Minnie's Pet Lamb by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26618/pg26618.txt", #Minnie's Pet Monkey by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33517/pg33517.txt", #Little Frankie on a Journey by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26497/pg26497.txt", #Bertie and the Gardeners; or, The Way to be Happy by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33521/pg33521.txt", #Little Frankie at His Plays by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/78964/pg78964.txt", #Lazy Robert; or, The Colonel's servant by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/73213/pg73213.txt", #Ida's new shoes by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/34830/pg34830.txt", #Little Frankie and his Mother by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/70168/pg70168.txt", #Up the ladder; or, striving and thriving by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33522/pg33522.txt", #Little Frankie and His Cousin by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/25201/pg25201.txt", #The Lost Kitty by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26617/pg26617.txt", #Minnie's Pet Parrot by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26620/pg26620.txt", #Minnie's Pet Horse by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/72280/pg72280.txt", #Gem of neatness : Or, the cousins by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33775/pg33775.txt", #Little Robins Learning to Fly by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/26616/pg26616.txt", #Minnie's Pet Dog by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/78578/pg78578.txt", #The load of chips by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/78705/pg78705.txt", #Out of the depths : or, The Rector's trial by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/77089/pg77089.txt", #Stopping the leak by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/69973/pg69973.txt", #Ingleside; or, Without Christ and with Him by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/43390/pg43390.txt", #The Factory Boy by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/71822/pg71822.txt", #The pearl of charity : or, the chain and seals. by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/35746/pg35746.txt", #The Pearl of Peace; or, The Little Peacemaker by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/74051/pg74051.txt", #The chest of tools by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/33523/pg33523.txt", #Little Frankie at School by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/35047/pg35047.txt", #Little Robins' Love One to Another by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/77532/pg77532.txt", #Bessie and the squirrels by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/73659/pg73659.txt", #Lily's birthday by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/74545/pg74545.txt", #The golden rule by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/70977/pg70977.txt", #Good for evil : or, Rose Cottage by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/72640/pg72640.txt", #The pearl of patience : Or, Maurice, and Kitty Maynard by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/71493/pg71493.txt", #Diligent Dick : or, the young farmer by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/72019/pg72019.txt", #Frankie's dog Tony by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/73637/pg73637.txt", #White and black lies : Or, truth better than falsehood by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/76354/pg76354.txt", #The breach of trust : or, The professor and possessor of piety by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/71245/pg71245.txt", #The new buggy by Madeline Leslie
    "https://www.gutenberg.org/cache/epub/57447/pg57447.txt", #The Romance of a Shop by Amy Levy
    "https://www.gutenberg.org/cache/epub/74419/pg74419.txt", #Reuben Sachs : a sketch by Amy Levy
    "https://www.gutenberg.org/cache/epub/59990/pg59990.txt", #Miss Meredith by Amy Levy
    "https://www.gutenberg.org/cache/epub/68274/pg68274.txt", #Neva's three lovers: a novel by Harriet Lewis
    "https://www.gutenberg.org/cache/epub/68439/pg68439.txt", #Neva's choice by Harriet Lewis
    "https://www.gutenberg.org/cache/epub/56426/pg56426.txt", #The Mummy! A Tale of the Twenty-Second Century by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/44018/pg44018.txt", #First Love: A Novel. Vol. 1 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/56566/pg56566.txt", #First Love: A Novel. Vol. 2 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/56935/pg56935.txt", #First Love: A Novel. Vol. 3 of 3 by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/35769/pg35769.txt", #Dilemmas of Pride, (Vol 1 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/35057/pg35057.txt", #Dilemmas of Pride, (Vol 2 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/35058/pg35058.txt", #Dilemmas of Pride, (Vol 3 of 3) by Mrs. Loudon
    "https://www.gutenberg.org/cache/epub/2007/pg2007.txt",   #We Two: A Novel by Edna Lyall
    "https://www.gutenberg.org/cache/epub/54100/pg54100.txt", #Wayfaring Men: A Novel by Edna Lyall
    "https://www.gutenberg.org/cache/epub/55825/pg55825.txt", #A Hardy Norseman by Edna Lyall
    "https://www.gutenberg.org/cache/epub/1273/pg1273.txt",   #The Autobiography of a Slander by Edna Lyall
    "https://www.gutenberg.org/cache/epub/1665/pg1665.txt",   #Derrick Vaughan, Novelist by Edna Lyall
    "https://www.gutenberg.org/cache/epub/78660/pg78660.txt", #Knight-errant by Edna Lyall
    "https://www.gutenberg.org/cache/epub/78456/pg78456.txt", #Donovan, Volume 1 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/cache/epub/78457/pg78457.txt", #Donovan, Volume 2 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/cache/epub/78458/pg78458.txt", #Donovan, Volume 3 (of 3) : A novel by Edna Lyall
    "https://www.gutenberg.org/cache/epub/57072/pg57072.txt", #Autobiography of a Child by Hannah Lynch
    "https://www.gutenberg.org/cache/epub/65098/pg65098.txt", #Daughters of Men by Hannah Lynch
    "https://www.gutenberg.org/cache/epub/79755/pg79755.txt", #Twilight : A story of two villages by Annette Lyster
    "https://www.gutenberg.org/cache/epub/76620/pg76620.txt", #Mother's golden guineas by Annette Lyster
    "https://www.gutenberg.org/cache/epub/74427/pg74427.txt", #Clarice Egerton's life story : or, What she could by Annette Lyster
    "https://www.gutenberg.org/cache/epub/71699/pg71699.txt", #Ralph Trulock's Christmas Roses by Annette Lyster
    "https://www.gutenberg.org/cache/epub/71484/pg71484.txt", #Heedless Hetty by Annette Lyster
    "https://www.gutenberg.org/cache/epub/79549/pg79549.txt", #Mrs. Rule's foundlings by Annette Lyster
    "https://www.gutenberg.org/cache/epub/77248/pg77248.txt", #Fan's silken string by Annette Lyster
    "https://www.gutenberg.org/cache/epub/76173/pg76173.txt", #Footprints : A story of the snow by Annette Lyster
    "https://www.gutenberg.org/cache/epub/72020/pg72020.txt", #Janet's boys by Annette Lyster
    "https://www.gutenberg.org/cache/epub/73812/pg73812.txt", #The boy who never lost a chance by Annette Lyster
    "https://www.gutenberg.org/cache/epub/33055/pg33055.txt", #Her Season in Bath: A Story of Bygone Days by Emma Marshall
    "https://www.gutenberg.org/cache/epub/33257/pg33257.txt", #Under the Mendips: A Tale by Emma Marshall
    "https://www.gutenberg.org/cache/epub/25026/pg25026.txt", #Bristol Bells: A Story of the Eighteenth Century by Emma Marshall
    "https://www.gutenberg.org/cache/epub/62548/pg62548.txt", #No. XIII; or, The Story of the Lost Vestal by Emma Marshall
    "https://www.gutenberg.org/cache/epub/35455/pg35455.txt", #A Flight with the Swallows; Or, Little Dorothy's Dream by Emma Marshall
    "https://www.gutenberg.org/cache/epub/33465/pg33465.txt", #Little Miss Joy by Emma Marshall
    "https://www.gutenberg.org/cache/epub/23797/pg23797.txt", #A True Friend: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/cache/epub/31106/pg31106.txt", #Brooke's Daughter: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/cache/epub/31375/pg31375.txt", #Under False Pretences: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/cache/epub/30110/pg30110.txt", #Name and Fame: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/cache/epub/31984/pg31984.txt", #A Life Sentence: A Novel by Adeline Sergeant
    "https://www.gutenberg.org/cache/epub/69984/pg69984.txt", #The mystery of Central Park : A novel by Nellie Bly
    "https://www.gutenberg.org/cache/epub/16144/pg16144.txt", #Harry by Fanny Wheeler Hart
    "https://www.gutenberg.org/cache/epub/56696/pg56696.txt", #Arqtiq: A Study of the Marvels at the North Pole by Anna Adolph
    "https://www.gutenberg.org/cache/epub/76289/pg76289.txt", #The breath of slander : or, Virtue triumphs by Ida Reade Allen
    "https://www.gutenberg.org/cache/epub/77537/pg77537.txt", #Heart to heart : or, A race for love by Ida Reade Allen
    "https://www.gutenberg.org/cache/epub/20525/pg20525.txt", #Isabel Leicester : a romance by Maude Alma
    "https://www.gutenberg.org/cache/epub/17913/pg17913.txt", #Clemence : the schoolmistress of Waveland by Retta B. Babcock
    "https://www.gutenberg.org/cache/epub/67809/pg67809.txt", #The Climbers by Lizzie Bates
    "https://www.gutenberg.org/cache/epub/67150/pg67150.txt", #"Bobbie", a Story of the Confederacy by Kate Langley Bosher
    "https://www.gutenberg.org/cache/epub/15244/pg15244.txt", #Lewie; Or, The Bended Twig by Sarah H. Bradford
    "https://www.gutenberg.org/cache/epub/54490/pg54490.txt", #Sweet Clover: A Romance of the White City by Clara Louise Burnham
    "https://www.gutenberg.org/cache/epub/36313/pg36313.txt", #Witch Winnie's Mystery, or The Old Oak Cabinet: The Story of a King's Daughter
    "https://www.gutenberg.org/cache/epub/34551/pg34551.txt", #Witch Winnie: The Story of a "King's Daughter" by Elizabeth W. Champney
    "https://www.gutenberg.org/cache/epub/10549/pg10549.txt", #A Romance of the Republic by Lydia Maria Child
    "https://www.gutenberg.org/cache/epub/9982/pg9982.txt",   #Philothea: A Grecian Romance by Lydia Maria Child
    "https://www.gutenberg.org/cache/epub/67918/pg67918.txt", #Little Pilgrim at Aunt Lou's by Ella Rodman Church
    "https://www.gutenberg.org/cache/epub/11723/pg11723.txt", #Among the Trees at Elmridge by Ella Rodman Church
    "https://www.gutenberg.org/cache/epub/11427/pg11427.txt", #A Grandmother's Recollections by Ella Rodman Church
    "https://www.gutenberg.org/cache/epub/33647/pg33647.txt", #Alida : or, Miscellaneous sketches of occurrences during the late American war…
    "https://www.gutenberg.org/cache/epub/67432/pg67432.txt", #An Experiment in Altruism by Margaret Pollock Sherwood
    "https://www.gutenberg.org/cache/epub/41917/pg41917.txt", #The Confounding of Camelia by Anne Douglas Sedgwick
    "https://www.gutenberg.org/cache/epub/42109/pg42109.txt", #The Dull Miss Archinard by Anne Douglas Sedgwick
    "https://www.gutenberg.org/cache/epub/18052/pg18052.txt", #Medoline Selwyn's Work by Mrs. J. J. Colter
    "https://www.gutenberg.org/cache/epub/31837/pg31837.txt", #Little Wolf: A Tale of the Western Frontier by Mary Ann Mann Cornelius
    "https://www.gutenberg.org/cache/epub/39709/pg39709.txt", #Mariposilla: A Novel by Mary Stewart Daggett
    "https://www.gutenberg.org/cache/epub/18478/pg18478.txt", #John Ward, Preacher by Margaret Wade Campbell Deland
    "https://www.gutenberg.org/cache/epub/53579/pg53579.txt", #The Wisdom of Fools by Margaret Wade Campbell Deland
    "https://www.gutenberg.org/cache/epub/34232/pg34232.txt", #From Kingdom to Colony by Mary Devereux
    "https://www.gutenberg.org/cache/epub/15402/pg15402.txt", #What Answer? by Anna E. Dickinson
    "https://www.gutenberg.org/cache/epub/68833/pg68833.txt", #The entertaining story of King Brondé, his Lily and his Rosebud by Abby Morton Diaz
    "https://www.gutenberg.org/cache/epub/764/pg764.txt",     #Hans Brinker; Or, The Silver Skates by Mary Mapes Dodge
    "https://www.gutenberg.org/cache/epub/28856/pg28856.txt", #Donald and Dorothy by Mary Mapes Dodge
    "https://www.gutenberg.org/cache/epub/8083/pg8083.txt",   #The Allis Family; or, Scenes of Western Life by Velda Allis Eddy
    "https://www.gutenberg.org/cache/epub/16741/pg16741.txt", #Aunt Phillis's Cabin; Or, Southern Life As It Is by Mary H. Eastman
    "https://www.gutenberg.org/cache/epub/18332/pg18332.txt", #The Harvest of Years by Martha Lewis Beckwith Ewell
    "https://www.gutenberg.org/cache/epub/34402/pg34402.txt", #Phases of an Inferior Planet by Ellen Anderson Gholson Glasgow
    "https://www.gutenberg.org/cache/epub/54708/pg54708.txt", #Camperdown; or, News from our neighbourhood by Mary Griffith
    "https://www.gutenberg.org/cache/epub/2385/pg2385.txt",   #Gala-Days by Gail Hamilton
    "https://www.gutenberg.org/cache/epub/54380/pg54380.txt", #A Battle of the Books, recorded by an unknown writer for the use of authors and…
    "https://www.gutenberg.org/cache/epub/17559/pg17559.txt", #On the Church Steps by Sarah C. Hallowell
    "https://www.gutenberg.org/cache/epub/79461/pg79461.txt", #Nora; vol. 1 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79462/pg79462.txt", #Nora; vol. 2 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79463/pg79463.txt", #Nora; vol. 3 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79388/pg79388.txt", #The two brothers; vol. 1 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79389/pg79389.txt", #The two brothers; vol. 2 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79390/pg79390.txt", #The two brothers; vol. 3 [of 3] by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/77990/pg77990.txt", #Violet Osborne, Volume 1 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/77991/pg77991.txt", #Violet Osborne, Volume 2 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/77992/pg77992.txt", #Violet Osborne, Volume 3 (of 3) by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79321/pg79321.txt", #Clare Abbey, volume 1 (of 2) : or, the trials of youth by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/79324/pg79324.txt", #Clare Abbey, volume 2 (of 2) : or, the trials of youth by Lady Emily Ponsonby
    "https://www.gutenberg.org/cache/epub/43529/pg43529.txt", #Secresy; or, Ruin on the Rock by E. Fenwick
    "https://www.gutenberg.org/cache/epub/43437/pg43437.txt", #Memoirs of Miss Sidney Biddulph by Frances Chamberlaine Sheridan
    "https://www.gutenberg.org/cache/epub/6086/pg6086.txt",   #The Scottish Chiefs by Jane Porter
    "https://www.gutenberg.org/cache/epub/6566/pg6566.txt",   #Thaddeus of Warsaw by Jane Porter
    "https://www.gutenberg.org/cache/epub/46570/pg46570.txt", #The Pastor's Fire-side Vol. 1 (of 4) by Jane Porter
    "https://www.gutenberg.org/cache/epub/46610/pg46610.txt", #The Pastor's Fire-side Vol. 2 (of 4) by Jane Porter
    "https://www.gutenberg.org/cache/epub/46637/pg46637.txt", #The Pastor's Fire-side Vol. 3 (of 4) by Jane Porter
    "https://www.gutenberg.org/cache/epub/46697/pg46697.txt", #The Pastor's Fire-side Vol. 4 (of 4) by Jane Porter
    "https://www.gutenberg.org/cache/epub/10848/pg10848.txt", #Natalie; Or, A Gem Among the Sea-Weeds by Emma V. Hallett
    "https://www.gutenberg.org/cache/epub/69466/pg69466.txt", #A few days in Athens by Frances Wright
    "https://www.gutenberg.org/cache/epub/3465/pg3465.txt",   #Under Two Flags by Ouida
    "https://www.gutenberg.org/cache/epub/51487/pg51487.txt", #Othmar by Ouida
    "https://www.gutenberg.org/cache/epub/7766/pg7766.txt",   #A Dog of Flanders by Ouida
    "https://www.gutenberg.org/cache/epub/39745/pg39745.txt", #Folle-Farine by Ouida
    "https://www.gutenberg.org/cache/epub/49305/pg49305.txt", #Princess Napraxine, Volume 1 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/50836/pg50836.txt", #Princess Napraxine, Volume 2 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/50849/pg50849.txt", #Princess Napraxine, Volume 3 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/13912/pg13912.txt", #Bébée; Or, Two Little Wooden Shoes by Ouida
    "https://www.gutenberg.org/cache/epub/52135/pg52135.txt", #Wanda, Vol. 1 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/52136/pg52136.txt", #Wanda, Vol. 2 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/52137/pg52137.txt", #Wanda, Vol. 3 (of 3) by Ouida
    "https://www.gutenberg.org/cache/epub/69446/pg69446.txt", #The Massarenes by Ouida
    "https://www.gutenberg.org/cache/epub/79472/pg79472.txt", #In a winter city : A story of the day by Ouida
    "https://www.gutenberg.org/cache/epub/71730/pg71730.txt", #A Provence rose by Ouida
    "https://www.gutenberg.org/cache/epub/77040/pg77040.txt", #Le Selve by Ouida
    "https://www.gutenberg.org/cache/epub/73201/pg73201.txt", #An altruist by Ouida
    "https://www.gutenberg.org/cache/epub/42093/pg42093.txt", #Morag: A Tale of the Highlands of Scotland by Janet Milne Rae
    "https://www.gutenberg.org/cache/epub/12765/pg12765.txt", #Geordie's Tryst: A Tale of Scottish Life by Janet Milne Rae
    "https://www.gutenberg.org/cache/epub/16300/pg16300.txt", #The History of Emily Montague by Frances Brooke
    "https://www.gutenberg.org/cache/epub/19458/pg19458.txt", #The loyalists : an historical novel, Vol. 1-3 by Jane West
    "https://www.gutenberg.org/cache/epub/40405/pg40405.txt", #Mary Seaham: A Novel. Volume 1 of 3 by Mrs. Grey
    "https://www.gutenberg.org/cache/epub/40406/pg40406.txt", #Mary Seaham: A Novel. Volume 2 of 3 by Mrs. Grey
    "https://www.gutenberg.org/cache/epub/40407/pg40407.txt", #Mary Seaham: A Novel. Volume 3 of 3 by Mrs. Grey
    "https://www.gutenberg.org/cache/epub/49663/pg49663.txt", #Adonijah: A Tale of the Jewish Dispersion. by Jane Margaret Strickland
    "https://www.gutenberg.org/cache/epub/44262/pg44262.txt", #The Spanish brothers : A tale of the sixteenth century by Deborah Alcock
    "https://www.gutenberg.org/cache/epub/49782/pg49782.txt", #The Czar : A tale of the time of the first Napoleon by Deborah Alcock
    "https://www.gutenberg.org/cache/epub/49915/pg49915.txt", #By far Euphrates : A tale by Deborah Alcock
    "https://www.gutenberg.org/cache/epub/77324/pg77324.txt", #The dark year of Dundee : A tale of the Scottish Reformation by Deborah Alcock
    "https://www.gutenberg.org/cache/epub/77308/pg77308.txt", #Under the Southern Cross : A tale of the New World by Deborah Alcock
    "https://www.gutenberg.org/cache/epub/66602/pg66602.txt", #At the Queen's Mercy by Mabel Fuller Blodgett
    "https://www.gutenberg.org/cache/epub/29524/pg29524.txt", #The Masked Bridal by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/19259/pg19259.txt", #His Heart's Queen by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/14427/pg14427.txt", #True Love's Reward by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/14425/pg14425.txt", #Mona; Or, The Secret of a Royal Mirror by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/38006/pg38006.txt", #The Heatherford Fortune by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/50909/pg50909.txt", #The Golden Key; Or, A Heart's Silent Worship by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/70479/pg70479.txt", #Geoffrey's victory; or, the double deception by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/64559/pg64559.txt", #The Magic Cameo: A Love Story by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/70696/pg70696.txt", #Stella Rosevelt : A novel by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/76066/pg76066.txt", #Wedded by fate : or, Sister Angela by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/11269/pg11269.txt", #Virgie's Inheritance by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/70862/pg70862.txt", #Earle Wayne's nobility by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/70252/pg70252.txt", #Threads gathered up : A sequel to "Virgie's Inheritance" by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/71118/pg71118.txt", #Brownie's triumph by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/70837/pg70837.txt", #Thrice wedded, but only once a wife by Mrs. Georgie Sheldon
    "https://www.gutenberg.org/cache/epub/43465/pg43465.txt", #The Kangaroo Hunters; Or, Adventures in the Bush by active 19th century Anne Bowman
    "https://www.gutenberg.org/cache/epub/4794/pg4794.txt",   #Dawn by Mrs. H. A. Adams
    "https://www.gutenberg.org/cache/epub/43149/pg43149.txt", #Waynflete by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43148/pg43148.txt", #An English Squire by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43121/pg43121.txt", #Amethyst: The Story of a Beauty by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43117/pg43117.txt", #Maud Florence Nellie; or, Don't care! by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43150/pg43150.txt", #The Constant Prince by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43162/pg43162.txt", #Hugh Crichton's Romance by Christabel R. Coleridge
    "https://www.gutenberg.org/cache/epub/43158/pg43158.txt", #Kingsworth; or, The Aim of a Life by Christabel R. Coleridge

    


]
