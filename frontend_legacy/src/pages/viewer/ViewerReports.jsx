import { useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";


import {

getViewerReports

} from "../../services/viewerService";





function ViewerReports(){



const [companyId,setCompanyId]=useState("");

const [report,setReport]=useState(null);

const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);







const loadReport = async()=>{


if(!companyId){


setMessage(
"Enter Company ID"
);


return;


}



try{


setLoading(true);



const data = await getViewerReports(

companyId

);



setReport(data);



}

catch(error){


console.log(error);


setMessage(

"Unable to load report"

);


}


finally{


setLoading(false);


}



};







return(


<DashboardLayout>





<h1>

Viewer Reports

</h1>



<p>

Explore ESGFIN assessment reports of companies

</p>









<ChartCard title="Search Company Report">





<div className="form-group">


<label>

Company ID

</label>



<input


type="number"


placeholder="Enter Company ID"


value={companyId}


onChange={(e)=>

setCompanyId(e.target.value)

}


/>


</div>







<button


className="primary-btn"


onClick={loadReport}


disabled={loading}


>


{

loading

?

"Loading..."

:

"View Report"

}



</button>







{

message &&

<p>

{message}

</p>


}



</ChartCard>









{

report &&


<ChartCard title="ESGFIN Assessment Report">





<table className="data-table">


<thead>


<tr>

<th>

Parameter

</th>


<th>

Score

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

0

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

0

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

0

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

"Not Available"

}

</td>


</tr>





</tbody>


</table>






</ChartCard>


}









</DashboardLayout>


);


}



export default ViewerReports;