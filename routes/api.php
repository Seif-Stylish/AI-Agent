<?php

use App\Http\Controllers\ApiController;
use Illuminate\Http\Request;
use Illuminate\Support\Facades\Route;

use Symfony\Component\Process\Process;
use Symfony\Component\Process\Exception\ProcessFailedException;

/*
|--------------------------------------------------------------------------
| API Routes
|--------------------------------------------------------------------------
|
| Here is where you can register API routes for your application. These
| routes are loaded by the RouteServiceProvider within a group which
| is assigned the "api" middleware group. Enjoy building your API!
|
*/




Route::post('/execute', function (Request $request) {
    $action = $request->input('action');

    if ($action === 'calculate_sum') {
        $a = $request->input('a');
        $b = $request->input('b');
        return response()->json(['result' => $a + $b]);
    }

    if ($action === 'get_weather') {
        $city = $request->input('city');
        return response()->json(['result' => "The weather in $city is sunny ☀️"]);
    }

    return response()->json(['result' => 'Unknown action'], 400);
});


Route::post('/chat', function (Request $request) {
    $message = $request->input('message');

    // Run the Python chatbot (run.py)
    $process = new Process(['python', 'run.py', $message]);
    $process->run();

    if (!$process->isSuccessful()) {
        throw new ProcessFailedException($process);
    }

    // Return chatbot reply
    return response()->json(['reply' => trim($process->getOutput())]);
});



Route::post('/chat', function (Request $request) {
    $message = $request->input('message');

    // Call your Python chatbot here
    $pythonUrl = "http://127.0.0.1:5000/chat"; // your Flask endpoint

    $client = new \GuzzleHttp\Client();
    try {
        $response = $client->post($pythonUrl, [
            'json' => ['message' => $message]
        ]);

        $data = json_decode($response->getBody(), true);
        return response()->json(['reply' => $data['reply'] ?? 'No reply']);
    } catch (\Exception $e) {
        return response()->json(['reply' => 'Error connecting to chatbot ❌']);
    }
});





Route::middleware('auth:sanctum')->get('/user', function (Request $request) {
    return $request->user();
});



Route::post('/execute', [ApiController::class, 'execute']);

