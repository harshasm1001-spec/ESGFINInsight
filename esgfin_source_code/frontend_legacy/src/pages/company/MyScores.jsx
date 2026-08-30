import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";


import ChartCard from "../../components/ChartCard";

import ScoreCard from "../../components/ScoreCard";



import {

getESGScore

} from "../../services/esgService";


import {

getFinancialScore

} from "../../services/financialService";


import {

getIntegratedAssessment

} from "../../services/integratedService";








function MyScores(){



const [esg,setESG]=useState(null);

const [financial,setFinancial]=useState(null);

const [integrated,setIntegrated]=useState(null);


const [loading,setLoading]=useState(true);

const [message,setMessage]=useState("");






// Temporary mapping for prototype demo
// Company ID is used for Financial + Integrated
// Document ID is used for ESG BRSR assessment

const companyId = 1;

const documentId = 1;









useEffect(()=>{


loadScores();


},[]);









const loadScores = async()=>{


try{


const [

esgData,

financialData,

integratedData

] = await Promise.all([





getESGScore(documentId),





getFinancialScore(companyId),





getIntegratedAssessment(companyId)





]);






setESG(esgData);


setFinancial(financialData);


setIntegrated(integratedData);



}

catch(error){


console.log(error);



setMessage(

"Unable to load scores"

);


}

finally{


setLoading(false);


}



};









if(loading){


return(


<DashboardLayout>


<h2>

Loading Scores...

</h2>


</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

My ESGFIN Scores

</h1>



<p>

Detailed assessment performance

</p>









{

message &&

<p>

{message}

</p>

}









<div className="score-grid">







<ScoreCard


title="ESG Score"


score={

esg?.esg_score ||

esg?.score ||

0

}


description="ESG Readiness"


icon="🌱"


/>











<ScoreCard


title="Financial Score"


score={

financial?.financial_score ||

financial?.score ||

0

}


description="Financial Compliance"


icon="💰"


/>











<ScoreCard


title="Integrated ESGFIN"


score={

integrated?.integrated_score ||

integrated?.integrated_esgfin_score ||

integrated?.score ||

0

}


description="Overall Performance"


icon="⭐"


/>









</div>









<ChartCard title="Assessment Summary">





<table className="data-table">


<thead>


<tr>


<th>

Assessment

</th>


<th>

Status

</th>


</tr>


</thead>








<tbody>



<tr>


<td>

ESG Assessment

</td>


<td>

{

esg ? "Completed" : "Pending"

}

</td>


</tr>







<tr>


<td>

Financial Assessment

</td>


<td>

{

financial ? "Completed" : "Pending"

}

</td>


</tr>







<tr>


<td>

Integrated Assessment

</td>


<td>

{

integrated ? "Completed" : "Pending"

}

</td>


</tr>






</tbody>


</table>







</ChartCard>













{

integrated &&


<ChartCard title="Performance Category">





<h2>

{

integrated.category ||

integrated.performance_category ||

"Not Available"

}

</h2>







</ChartCard>


}









</DashboardLayout>


);


}



export default MyScores;