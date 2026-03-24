const URL = "https://teachablemachine.withgoogle.com/models/cJKHbEniV/";

let model;
let modelReady = false;

document.addEventListener("DOMContentLoaded", () => {

    const video = document.getElementById("camera");
    const canvas = document.getElementById("canvas");
    const btn = document.getElementById("btnFoto");
    const result = document.getElementById("result");

    console.log("JS cargado");

    // 🎥 CAMARA
    navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => {
        video.srcObject = stream;
    });

    // 🤖 MODELO
    async function cargarModelo(){
        try{
            result.innerHTML = "⏳ Cargando modelo...";

            model = await tmImage.load(
                URL + "model.json",
                URL + "metadata.json"
            );

            modelReady = true;
            result.innerHTML = "✅ Modelo listo";

            console.log("Modelo OK");

        } catch(err){
            console.error(err);
            result.innerHTML = "❌ Error modelo";
        }
    }

    cargarModelo();

    // 🔥 BOTÓN (ESTO ES LO IMPORTANTE)
    btn.onclick = async function(){

        console.log("CLICK OK");

        const ctx = canvas.getContext("2d");

        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        ctx.drawImage(video, 0, 0);

        if(modelReady){
            const pred = await model.predict(canvas);

            let mejor = pred[0];

            for(let i=1;i<pred.length;i++){
                if(pred[i].probability > mejor.probability){
                    mejor = pred[i];
                }
            }

            result.innerHTML =
            "📱 " + mejor.className +
            " (" + (mejor.probability * 100).toFixed(2) + "%)";
        } else {
            result.innerHTML = "⚠️ Modelo no listo";
        }
    };

});