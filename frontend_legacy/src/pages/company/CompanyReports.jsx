import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";


import {

getCompanyReport

} from "../../services/companyService";






function CompanyReports(){



const companyId = 1;
// Later replace with logged-in company id



const [report,setReport]=useState(null);

const [loading,setLoading]=useState(true);

const [message,setMessage]=useState("");









useEffect(()=>{


loadReport();


},[]);









const loadReport = async()=>{


try{


const data = await getCompanyReport(

companyId

);



setReport(data);



}

catch(error){


console.log(error);


setMessage(

"Unable to load company report"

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

Loading Report...

</h2>


</DashboardLayout>


);


}









return(


<DashboardLayout>





<h1>

Company Assessment Reports

</h1>



<p>

View generated ESGFIN assessment reports

</p>









{

message &&

<p>

{message}

</p>

}









{

report &&


<>



<ChartCard title="Assessment Summary">





<table className="data-table">


<thead>


<tr>

<th>

Assessment

</th>


<th>

Score / Status

</th>


</tr>


</thead>





<tbody>



<tr>


<td>

ESG Readiness Score

</td>


<td>

{

report.esg_score ||

"Not Generated"

}

</td>


</tr>





<tr>


<td>

Financial Compliance Score

</td>


<td>

{

report.financial_score ||

"Not Generated"

}

</td>


</tr>





<tr>


<td>

Integrated ESGFIN Score

</td>


<td>

{

report.integrated_score ||

report.score ||

"Not Generated"

}

</td>


</tr>





<tr>


<td>

Performance Category

</td>


<td>

{

report.category ||

"Pending"

}

</td>


</tr>





<tr>


<td>

Assessment Status

</td>


<td>

{

report.status ||

"Under Review"

}

</td>


</tr>



</tbody>


</table>







</ChartCard>









<ChartCard title="Available Reports">





<ul>


<li>

🌱 ESG Assessment Report

</li>


<li>

💰 Financial Compliance Report

</li>


<li>

⭐ Integrated ESGFIN Report

</li>


<li>

🤖 AI Gap & Recommendation Report

</li>


</ul>







</ChartCard>



</>


}









</DashboardLayout>


);


}



export default CompanyReports;