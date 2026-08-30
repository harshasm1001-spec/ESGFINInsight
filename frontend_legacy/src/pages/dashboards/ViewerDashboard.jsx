import { useEffect, useState } from "react";


import DashboardLayout from "../../layouts/DashboardLayout";

import ChartCard from "../../components/ChartCard";

import ScoreCard from "../../components/ScoreCard";


import {

getCompanies,

getDocuments

} from "../../services/adminService";


import {

getESGScore

} from "../../services/esgService";


import {

getFinancialScore

} from "../../services/financialService";


import {

generateIntegratedAssessment

} from "../../services/integratedService";







function ViewerDashboard(){



const [companies,setCompanies]=useState([]);

const [documents,setDocuments]=useState([]);


const [companyId,setCompanyId]=useState("");

const [documentId,setDocumentId]=useState("");



const [esgScore,setESGScore]=useState(null);

const [financialScore,setFinancialScore]=useState(null);

const [integratedScore,setIntegratedScore]=useState(null);



const [message,setMessage]=useState("");

const [loading,setLoading]=useState(false);








useEffect(()=>{


loadData();


},[]);








const loadData=async()=>{


try{


const companyData = await getCompanies();

const documentData = await getDocuments();



setCompanies(companyData || []);

setDocuments(documentData || []);



}

catch(error){


console.log(error);


setMessage(
"Unable to load companies"
);


}


};










const selectCompany=(id)=>{


setCompanyId(id);



const brsr = documents.find(

doc =>

doc.company_id === Number(id)

&&

doc.document_type === "BRSR"

);



if(brsr){


setDocumentId(brsr.id);


}

else{


setDocumentId("");

setMessage(
"BRSR document not found"
);


}


};









const loadPerformance=async()=>{


if(!companyId){


setMessage(
"Select company first"
);


return;


}



try{


setLoading(true);

setMessage("");





// ESG SCORE

const esg = await getESGScore(

documentId

);




// FINANCIAL SCORE

const financial = await getFinancialScore(

companyId

);




// INTEGRATED SCORE

const integrated = await generateIntegratedAssessment(

companyId,

documentId

);





setESGScore(esg);

setFinancialScore(financial);

setIntegratedScore(integrated);



}

catch(error){


console.log(error);


setMessage(
"Unable to load performance"
);


}

finally{


setLoading(false);


}


};









return(


<DashboardLayout>





<h1>

Viewer Dashboard

</h1>


<p>

Company ESGFIN Performance Overview

</p>








<ChartCard title="Select Company">



<select


value={companyId}


onChange={(e)=>

selectCompany(e.target.value)

}


>


<option value="">

Select Company

</option>



{

companies.map(company=>(


<option

key={company.id}

value={company.id}

>


{company.company_name}


</option>


))


}



</select>







<br/><br/>






<button


className="primary-btn"


onClick={loadPerformance}


disabled={loading}


>


{

loading

?

"Loading..."

:

"View Performance"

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

(esgScore || financialScore || integratedScore) &&


<div className="score-grid">






<ScoreCard

title="ESG Score"

score={

esgScore?.final_esg_score ||

esgScore?.esg_score ||

0

}

description="ESG Readiness"

icon="🌱"

/>









<ScoreCard

title="Financial Compliance Score"

score={

financialScore?.financial_compliance_score ||

financialScore?.financial_score ||

0

}

description="Financial Performance"

icon="💰"

/>









<ScoreCard

title="Integrated ESGFIN Score"

score={

integratedScore?.integrated_esgfin_score ||

integratedScore?.integrated_score ||

integratedScore?.score ||

0

}

description="Final Assessment"

icon="⭐"

/>






</div>


}









</DashboardLayout>


);


}



export default ViewerDashboard;