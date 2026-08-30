import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";


import {

getRankings

} from "../../services/viewerService";







function Ranking(){



const [rankings,setRankings]=useState([]);

const [loading,setLoading]=useState(true);

const [message,setMessage]=useState("");









useEffect(()=>{


loadRanking();


},[]);









const loadRanking = async()=>{


try{


const data = await getRankings();


setRankings(

data || []

);


}


catch(error){


console.log(error);


setMessage(

"Unable to load rankings"

);


}


finally{


setLoading(false);


}



};









return(


<DashboardLayout>





<h1>

ESGFIN Company Ranking

</h1>



<p>

Rank companies based on integrated ESG and financial performance

</p>









<ChartCard title="Company Ranking">






{

loading &&

<p>

Loading rankings...

</p>

}









{

message &&

<p>

{message}

</p>

}









<table className="data-table">


<thead>


<tr>


<th>

Rank

</th>


<th>

Company

</th>


<th>

ESG Score

</th>


<th>

Financial Score

</th>


<th>

Integrated Score

</th>


<th>

Category

</th>


</tr>


</thead>







<tbody>


{

rankings.length > 0

?

rankings.map(

(company,index)=>(


<tr key={index}>


<td>

{index+1}

</td>



<td>

{

company.company_name ||

company.name

}

</td>



<td>

{

company.esg_score ||

0

}

</td>



<td>

{

company.financial_score ||

0

}

</td>



<td>

{

company.integrated_score ||

company.score ||

0

}

</td>



<td>

{

company.category ||

""

}

</td>



</tr>


)


)

:

<tr>


<td

colSpan="6"

className="empty-data"

>

No ranking data available

</td>


</tr>


}



</tbody>


</table>







</ChartCard>








</DashboardLayout>


);


}



export default Ranking;